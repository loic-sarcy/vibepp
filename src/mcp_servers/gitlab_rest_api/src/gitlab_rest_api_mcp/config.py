"""Configuration management for GitLab REST API MCP Server."""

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
    timeout: float = Field(
        default=30.0,
        description="HTTP request timeout in seconds",
    )
    ssl_verify: bool = Field(
        default=True,
        description="Verify SSL certificates",
    )


class ServerSettings(BaseSettings):
    """MCP Server configuration settings."""

    model_config = SettingsConfigDict(
        env_prefix="MCP_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    host: str = Field(
        default="0.0.0.0",
        description="Server host address",
    )
    port: int = Field(
        default=8000,
        description="Server port",
    )


def get_gitlab_settings() -> GitLabSettings:
    """Create and return GitLab settings instance."""
    return GitLabSettings()


def get_server_settings() -> ServerSettings:
    """Create and return server settings instance."""
    return ServerSettings()
