"""Configuration management for GitLab MCP Server."""

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class GitLabSettings(BaseSettings):
    """GitLab API configuration settings.

    Configuration can be provided via environment variables or .env file.
    Environment variables should be prefixed with GITLAB_.
    """

    model_config = SettingsConfigDict(
        env_prefix="GITLAB_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    url: str = Field(
        default="https://gitlab.com",
        description="GitLab instance URL",
    )
    token: str = Field(
        default="",
        description="GitLab private access token",
    )
    api_version: str = Field(
        default="v4",
        description="GitLab API version",
    )
    timeout: float = Field(
        default=30.0,
        description="HTTP request timeout in seconds",
    )

    @property
    def api_base_url(self) -> str:
        """Return the full API base URL."""
        base = self.url.rstrip("/")
        return f"{base}/api/{self.api_version}"


def get_settings() -> GitLabSettings:
    """Create and return GitLab settings instance."""
    return GitLabSettings()
