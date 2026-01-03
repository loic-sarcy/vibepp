"""GitLab client wrapper using python-gitlab library."""

from __future__ import annotations

import logging
from typing import Any

import gitlab
from gitlab.exceptions import GitlabError

from .config import GitLabSettings

logger = logging.getLogger(__name__)


class GitLabClientError(Exception):
    """Custom exception for GitLab client errors."""

    def __init__(
        self,
        message: str,
        status_code: int | None = None,
        response_body: dict[str, Any] | None = None,
    ) -> None:
        """Initialize the error.

        Args:
            message: Error message
            status_code: HTTP status code if available
            response_body: Response body if available
        """
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.response_body = response_body


class GitLabClient:
    """Wrapper around python-gitlab library.

    Provides a simplified interface to GitLab API operations
    with proper error handling and serialization.
    """

    def __init__(self, settings: GitLabSettings) -> None:
        """Initialize the GitLab client.

        Args:
            settings: GitLab configuration settings
        """
        self._settings = settings
        self._gl = gitlab.Gitlab(
            url=settings.url,
            private_token=settings.token,
            timeout=settings.timeout,
            ssl_verify=settings.ssl_verify,
        )
        logger.info("GitLab client initialized for %s", settings.url)

    @property
    def gitlab(self) -> gitlab.Gitlab:
        """Return the underlying python-gitlab client."""
        return self._gl

    def auth(self) -> None:
        """Authenticate and verify the connection."""
        try:
            self._gl.auth()
            logger.info("Successfully authenticated to GitLab")
        except GitlabError as e:
            raise GitLabClientError(
                message=f"Authentication failed: {e}",
                status_code=getattr(e, "response_code", None),
            ) from e

    @staticmethod
    def serialize_object(obj: Any) -> Any:
        """Serialize a GitLab object to a dictionary.

        Args:
            obj: GitLab object or primitive value

        Returns:
            Serialized representation
        """
        if obj is None:
            return None

        if isinstance(obj, (str, int, float, bool)):
            return obj

        if isinstance(obj, list):
            return [GitLabClient.serialize_object(item) for item in obj]

        if isinstance(obj, dict):
            return {k: GitLabClient.serialize_object(v) for k, v in obj.items()}

        # Handle GitLab objects with attributes
        if hasattr(obj, "attributes"):
            return dict(obj.attributes)

        # Handle other objects with __dict__
        if hasattr(obj, "__dict__"):
            return {
                k: GitLabClient.serialize_object(v)
                for k, v in obj.__dict__.items()
                if not k.startswith("_")
            }

        # Fallback to string representation
        return str(obj)

    @staticmethod
    def serialize_list(items: list[Any]) -> list[dict[str, Any]]:
        """Serialize a list of GitLab objects.

        Args:
            items: List of GitLab objects

        Returns:
            List of serialized dictionaries
        """
        return [GitLabClient.serialize_object(item) for item in items]
