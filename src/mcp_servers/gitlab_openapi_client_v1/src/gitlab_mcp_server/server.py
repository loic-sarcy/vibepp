"""HTTP/SSE server for exposing GitLab MCP over the network."""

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

from .client import GitLabClient, GitLabAPIError
from .config import get_settings
from .handlers import ToolHandler
from .tools import ALL_TOOLS

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


def create_mcp_server(client: GitLabClient) -> Server:
    """Create the MCP server instance.

    Args:
        client: GitLab API client

    Returns:
        Configured MCP Server instance
    """
    handler = ToolHandler(client)
    server = Server("gitlab-mcp-server")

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
            response_text = json.dumps(result, indent=2, ensure_ascii=False)
            return [TextContent(type="text", text=response_text)]

        except GitLabAPIError as e:
            error_response = {
                "error": True,
                "status_code": e.status_code,
                "message": e.message,
            }
            if e.response_body:
                error_response["details"] = e.response_body
            return [
                TextContent(
                    type="text",
                    text=json.dumps(error_response, indent=2, ensure_ascii=False),
                )
            ]

        except Exception as e:
            logger.exception("Error executing tool %s", name)
            return [
                TextContent(
                    type="text",
                    text=json.dumps({"error": True, "message": str(e)}, indent=2),
                )
            ]

    return server


def create_app(client: GitLabClient) -> Starlette:
    """Create the Starlette ASGI application.

    Args:
        client: GitLab API client

    Returns:
        Configured Starlette application
    """
    mcp_server = create_mcp_server(client)
    sse_transport = SseServerTransport("/messages/")

    async def handle_sse(request: Request):
        """Handle SSE connections for MCP."""
        logger.info(
            "New SSE connection from %s",
            request.client.host if request.client else "unknown",
        )
        async with sse_transport.connect_sse(
            request.scope, request.receive, request._send
        ) as streams:
            await mcp_server.run(
                streams[0],
                streams[1],
                mcp_server.create_initialization_options(),
            )

    async def handle_messages(request: Request):
        """Handle POST messages for MCP."""
        await sse_transport.handle_post_message(
            request.scope, request.receive, request._send
        )

    async def health_check(request: Request):
        """Health check endpoint."""
        return JSONResponse({
            "status": "healthy",
            "service": "gitlab-mcp-server",
            "tools_count": len(ALL_TOOLS),
        })

    async def list_tools_http(request: Request):
        """HTTP endpoint to list available tools."""
        tools_info = [
            {
                "name": tool.name,
                "description": tool.description,
            }
            for tool in ALL_TOOLS
        ]
        return JSONResponse({"tools": tools_info})

    routes = [
        Route("/health", health_check, methods=["GET"]),
        Route("/tools", list_tools_http, methods=["GET"]),
        Route("/sse", handle_sse, methods=["GET"]),
        Route("/messages/", handle_messages, methods=["POST"]),
    ]

    app = Starlette(routes=routes)

    # Add CORS middleware for cross-origin requests
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # Configure appropriately for production
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    return app


async def run_http_server(host: str = "0.0.0.0", port: int = 8000) -> None:
    """Run the HTTP/SSE server.

    Args:
        host: Host to bind to
        port: Port to listen on
    """
    import uvicorn

    settings = get_settings()
    client = GitLabClient(settings)

    app = create_app(client)

    logger.info("Starting GitLab MCP Server on http://%s:%d", host, port)
    logger.info("SSE endpoint: http://%s:%d/sse", host, port)
    logger.info("Health check: http://%s:%d/health", host, port)

    config = uvicorn.Config(
        app,
        host=host,
        port=port,
        log_level="info",
    )
    server = uvicorn.Server(config)

    try:
        await server.serve()
    finally:
        await client.close()


def main_http() -> None:
    """Main entry point for HTTP server."""
    parser = argparse.ArgumentParser(description="GitLab MCP Server (HTTP/SSE)")
    parser.add_argument(
        "--host",
        default=os.environ.get("MCP_HOST", "0.0.0.0"),
        help="Host to bind to (default: 0.0.0.0)",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=int(os.environ.get("MCP_PORT", "8000")),
        help="Port to listen on (default: 8000)",
    )
    args = parser.parse_args()

    try:
        asyncio.run(run_http_server(host=args.host, port=args.port))
    except KeyboardInterrupt:
        logger.info("Server stopped by user.")


if __name__ == "__main__":
    main_http()
