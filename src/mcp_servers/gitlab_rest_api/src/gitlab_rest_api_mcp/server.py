"""HTTP/SSE server for GitLab REST API MCP Server."""

from __future__ import annotations

import argparse
import asyncio
import json
import logging
import os
from typing import Any

from mcp.server import Server
from mcp.server.sse import SseServerTransport
from mcp.types import TextContent
from starlette.applications import Starlette
from starlette.middleware.cors import CORSMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse
from starlette.routing import Route

from .client import GitLabClient, GitLabClientError
from .config import get_gitlab_settings, get_server_settings
from .handlers import ToolHandler
from .tools import ALL_TOOLS

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


def create_mcp_server(client: GitLabClient) -> Server:
    """Create the MCP server instance."""
    handler = ToolHandler(client)
    server = Server("gitlab-rest-api-mcp-server")

    @server.list_tools()
    async def list_tools() -> list:
        """Return the list of available tools."""
        return ALL_TOOLS

    @server.call_tool()
    async def call_tool(name: str, arguments: dict[str, Any]) -> list[TextContent]:
        """Execute a tool and return results."""
        logger.info("Executing tool: %s", name)
        try:
            result = await handler.execute(name, arguments)
            response_text = json.dumps(result, indent=2, ensure_ascii=False, default=str)
            return [TextContent(type="text", text=response_text)]
        except GitLabClientError as e:
            error_response = {"error": True, "status_code": e.status_code, "message": e.message}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        except Exception as e:
            logger.exception("Error executing tool %s", name)
            return [TextContent(type="text", text=json.dumps({"error": True, "message": str(e)}, indent=2))]

    return server


def create_app(client: GitLabClient) -> Starlette:
    """Create the Starlette ASGI application."""
    mcp_server = create_mcp_server(client)
    sse_transport = SseServerTransport("/messages/")

    async def handle_sse(request: Request):
        """Handle SSE connections for MCP."""
        async with sse_transport.connect_sse(
            request.scope, request.receive, request._send
        ) as streams:
            await mcp_server.run(
                streams[0], streams[1], mcp_server.create_initialization_options()
            )

    async def handle_messages(request: Request):
        """Handle POST messages for MCP."""
        await sse_transport.handle_post_message(
            request.scope, request.receive, request._send
        )

    async def health_check(request: Request):
        """Health check endpoint."""
        return JSONResponse({"status": "healthy", "server": "gitlab-rest-api-mcp"})

    async def list_tools_endpoint(request: Request):
        """List available tools endpoint."""
        tools = [{"name": t.name, "description": t.description} for t in ALL_TOOLS]
        return JSONResponse({"tools": tools, "count": len(tools)})

    routes = [
        Route("/health", health_check, methods=["GET"]),
        Route("/tools", list_tools_endpoint, methods=["GET"]),
        Route("/sse", handle_sse, methods=["GET"]),
        Route("/messages/", handle_messages, methods=["POST"]),
    ]

    app = Starlette(routes=routes)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    return app


def main_http():
    """Main entry point for HTTP/SSE server."""
    import uvicorn

    gitlab_settings = get_gitlab_settings()
    server_settings = get_server_settings()

    if not gitlab_settings.token:
        logger.warning("GITLAB_TOKEN not set. Some operations may fail.")

    client = GitLabClient(gitlab_settings)
    app = create_app(client)

    logger.info("Starting GitLab REST API MCP Server on %s:%d", server_settings.host, server_settings.port)
    logger.info("GitLab URL: %s", gitlab_settings.url)
    logger.info("Tools available: %d", len(ALL_TOOLS))

    uvicorn.run(app, host=server_settings.host, port=server_settings.port)


if __name__ == "__main__":
    main_http()
