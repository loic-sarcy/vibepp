# GitLab MCP Server

A Model Context Protocol (MCP) server that exposes GitLab REST API endpoints to MCP clients.

## Features

This server provides MCP tools for interacting with GitLab, including:

### Projects
- `gitlab_list_projects` - List all accessible projects
- `gitlab_get_project` - Get project details
- `gitlab_create_project` - Create a new project

### Branches
- `gitlab_list_branches` - List repository branches
- `gitlab_get_branch` - Get branch details
- `gitlab_create_branch` - Create a new branch
- `gitlab_delete_branch` - Delete a branch

### Merge Requests
- `gitlab_list_merge_requests` - List merge requests
- `gitlab_get_merge_request` - Get merge request details
- `gitlab_create_merge_request` - Create a merge request
- `gitlab_update_merge_request` - Update a merge request
- `gitlab_accept_merge_request` - Accept and merge

### Issues
- `gitlab_list_issues` - List project issues
- `gitlab_get_issue` - Get issue details
- `gitlab_create_issue` - Create an issue
- `gitlab_update_issue` - Update an issue

### CI/CD Pipelines
- `gitlab_list_pipelines` - List pipelines
- `gitlab_get_pipeline` - Get pipeline details
- `gitlab_create_pipeline` - Trigger a new pipeline
- `gitlab_retry_pipeline` - Retry a failed pipeline
- `gitlab_cancel_pipeline` - Cancel a running pipeline

### Jobs
- `gitlab_list_jobs` - List project jobs
- `gitlab_get_job` - Get job details
- `gitlab_retry_job` - Retry a job
- `gitlab_play_job` - Trigger a manual job

### Repository Files
- `gitlab_get_file` - Get file content
- `gitlab_create_file` - Create a file
- `gitlab_update_file` - Update a file
- `gitlab_delete_file` - Delete a file

### Groups
- `gitlab_list_groups` - List accessible groups
- `gitlab_get_group` - Get group details

### Users
- `gitlab_get_current_user` - Get authenticated user info
- `gitlab_list_users` - List users

### CI/CD Variables
- `gitlab_list_project_variables` - List project CI/CD variables
- `gitlab_create_project_variable` - Create a variable

### Metadata
- `gitlab_get_version` - Get GitLab version
- `gitlab_get_metadata` - Get instance metadata

## Installation

### Using pip

```bash
cd gitlab_mcp_server
pip install -e .
```

### Using uv (recommended)

```bash
cd gitlab_mcp_server
uv pip install -e .
```

## Configuration

The server is configured via environment variables or a `.env` file:

| Variable | Description | Default |
|----------|-------------|---------|
| `GITLAB_URL` | GitLab instance URL | `https://gitlab.com` |
| `GITLAB_TOKEN` | Personal access token | (required) |
| `GITLAB_API_VERSION` | API version | `v4` |
| `GITLAB_TIMEOUT` | Request timeout (seconds) | `30` |
| `MCP_HOST` | HTTP server bind address | `0.0.0.0` |
| `MCP_PORT` | HTTP server port | `8000` |

### Creating a GitLab Access Token

1. Go to GitLab → Settings → Access Tokens
2. Create a token with appropriate scopes:
   - `api` - Full API access
   - `read_api` - Read-only API access
   - `read_repository` - Read repository
   - `write_repository` - Write repository

### Example `.env` file

```bash
GITLAB_URL=https://gitlab.com
GITLAB_TOKEN=glpat-xxxxxxxxxxxxxxxxxxxx

# HTTP/SSE server
MCP_HOST=0.0.0.0
MCP_PORT=8000
```

## Running the Server

### Command line

```bash
# Default: listens on 0.0.0.0:8000
gitlab-mcp-server

# Custom host and port
gitlab-mcp-server --host 192.168.1.100 --port 3000
```

### Via Python

```bash
python -m gitlab_mcp_server.server
```

### HTTP/SSE Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/sse` | GET | SSE connection for MCP clients |
| `/messages/` | POST | MCP message endpoint |
| `/health` | GET | Health check |
| `/tools` | GET | List available tools (JSON) |

#### Connecting remote clients

Use the SSE URL to connect MCP clients from other machines:

```
http://<SERVER_IP>:8000/sse
```

## MCP Client Configuration

### Claude Desktop

Add to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "gitlab": {
      "command": "gitlab-mcp-server",
      "env": {
        "GITLAB_URL": "https://gitlab.com",
        "GITLAB_TOKEN": "your-token-here"
      }
    }
  }
}
```

### Using with uv

```json
{
  "mcpServers": {
    "gitlab": {
      "command": "uv",
      "args": [
        "--directory",
        "/path/to/gitlab_mcp_server",
        "run",
        "gitlab-mcp-server"
      ],
      "env": {
        "GITLAB_URL": "https://gitlab.com",
        "GITLAB_TOKEN": "your-token-here"
      }
    }
  }
}
```

## Usage Examples

Once connected to an MCP client, you can use natural language to interact with GitLab:

- "List my GitLab projects"
- "Get the details of project namespace/project-name"
- "Create a new branch 'feature/new-feature' from main in project 123"
- "List open merge requests in project my-group/my-project"
- "Create an issue titled 'Bug fix needed' in project 456"
- "Get the status of pipeline 789 in project my-project"
- "Show me the content of README.md in project my-org/my-repo"

## Development

### Install development dependencies

```bash
pip install -e ".[dev]"
```

### Run tests

```bash
pytest
```

### Type checking

```bash
mypy src/
```

### Linting

```bash
ruff check src/
ruff format src/
```

## Project Structure

```
gitlab_openapi_client/
├── pyproject.toml          # Project configuration
├── README.md               # This file
├── .env.example            # Environment variables template
└── src/
    └── gitlab_mcp_server/
        ├── __init__.py     # Package init
        ├── config.py       # Configuration management
        ├── client.py       # GitLab HTTP client
        ├── tools.py        # MCP tool definitions
        ├── handlers.py     # Tool execution handlers
        └── server.py       # MCP HTTP/SSE server
```

## License

MIT License
