"""HTTP client for GitLab REST API."""

from __future__ import annotations

import logging
from typing import Any
from urllib.parse import quote

import httpx

from .config import GitLabSettings

logger = logging.getLogger(__name__)


class GitLabAPIError(Exception):
    """Exception raised for GitLab API errors."""

    def __init__(self, status_code: int, message: str, response_body: Any = None) -> None:
        """Initialize GitLab API error.

        Args:
            status_code: HTTP status code
            message: Error message
            response_body: Optional response body for debugging
        """
        self.status_code = status_code
        self.message = message
        self.response_body = response_body
        super().__init__(f"GitLab API Error ({status_code}): {message}")


class GitLabClient:
    """Async HTTP client for GitLab REST API.

    Provides methods to interact with GitLab API endpoints with proper
    authentication and error handling.
    """

    def __init__(self, settings: GitLabSettings) -> None:
        """Initialize GitLab client.

        Args:
            settings: GitLab configuration settings
        """
        self._settings = settings
        self._client: httpx.AsyncClient | None = None

    async def _get_client(self) -> httpx.AsyncClient:
        """Get or create the HTTP client instance."""
        if self._client is None or self._client.is_closed:
            headers = {"Accept": "application/json"}
            if self._settings.token:
                headers["Private-Token"] = self._settings.token

            self._client = httpx.AsyncClient(
                base_url=self._settings.api_base_url,
                headers=headers,
                timeout=self._settings.timeout,
            )
        return self._client

    async def close(self) -> None:
        """Close the HTTP client."""
        if self._client is not None and not self._client.is_closed:
            await self._client.aclose()
            self._client = None

    @staticmethod
    def encode_path_param(value: str | int) -> str:
        """URL-encode a path parameter (for project/group paths).

        Args:
            value: The value to encode

        Returns:
            URL-encoded string
        """
        if isinstance(value, int):
            return str(value)
        return quote(str(value), safe="")

    async def _handle_response(self, response: httpx.Response) -> Any:
        """Handle API response and raise appropriate errors.

        Args:
            response: HTTP response object

        Returns:
            Parsed JSON response or empty dict for 204 responses

        Raises:
            GitLabAPIError: If the response indicates an error
        """
        if response.status_code == 204:
            return {"status": "success", "message": "Operation completed successfully"}

        try:
            data = response.json()
        except Exception:
            data = response.text

        if response.is_success:
            return data

        error_message = data.get("message", str(data)) if isinstance(data, dict) else str(data)
        raise GitLabAPIError(response.status_code, error_message, data)

    async def get(
        self,
        endpoint: str,
        params: dict[str, Any] | None = None,
    ) -> Any:
        """Perform GET request.

        Args:
            endpoint: API endpoint path
            params: Optional query parameters

        Returns:
            Parsed JSON response
        """
        client = await self._get_client()
        logger.debug("GET %s params=%s", endpoint, params)
        response = await client.get(endpoint, params=params)
        return await self._handle_response(response)

    async def post(
        self,
        endpoint: str,
        data: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
    ) -> Any:
        """Perform POST request.

        Args:
            endpoint: API endpoint path
            data: Optional request body
            params: Optional query parameters

        Returns:
            Parsed JSON response
        """
        client = await self._get_client()
        logger.debug("POST %s data=%s params=%s", endpoint, data, params)
        response = await client.post(endpoint, json=data, params=params)
        return await self._handle_response(response)

    async def put(
        self,
        endpoint: str,
        data: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
    ) -> Any:
        """Perform PUT request.

        Args:
            endpoint: API endpoint path
            data: Optional request body
            params: Optional query parameters

        Returns:
            Parsed JSON response
        """
        client = await self._get_client()
        logger.debug("PUT %s data=%s params=%s", endpoint, data, params)
        response = await client.put(endpoint, json=data, params=params)
        return await self._handle_response(response)

    async def delete(
        self,
        endpoint: str,
        params: dict[str, Any] | None = None,
    ) -> Any:
        """Perform DELETE request.

        Args:
            endpoint: API endpoint path
            params: Optional query parameters

        Returns:
            Parsed JSON response
        """
        client = await self._get_client()
        logger.debug("DELETE %s params=%s", endpoint, params)
        response = await client.delete(endpoint, params=params)
        return await self._handle_response(response)
