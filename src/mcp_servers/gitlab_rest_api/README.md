# GitLab REST API MCP Server

An MCP (Model Context Protocol) server that exposes the GitLab REST API through HTTP with SSE (Server-Sent Events) transport. This server uses the [python-gitlab](https://python-gitlab.readthedocs.io/) library to provide comprehensive access to GitLab's API.

## Features

- Full access to GitLab REST API through MCP tools
- HTTP/SSE transport for network connectivity
- Comprehensive coverage of GitLab API endpoints:
  - Projects management
  - Groups management
  - Users and authentication
  - Merge requests
  - Issues
  - Pipelines and jobs
  - Commits and branches
  - Repository files
  - CI/CD variables
  - Runners
  - Labels and milestones
  - Webhooks
  - And much more...

## Installation

```bash
pip install -e .
```

## Configuration

Configure the server using environment variables or a `.env` file:

```env
GITLAB_URL=https://gitlab.com
GITLAB_TOKEN=your-private-access-token
GITLAB_TIMEOUT=30.0
MCP_HOST=0.0.0.0
MCP_PORT=8000
```

## Usage

### Run the HTTP/SSE Server

```bash
gitlab-rest-api-mcp
```

Or with custom host/port:

```bash
MCP_HOST=127.0.0.1 MCP_PORT=9000 gitlab-rest-api-mcp
```

### Docker

Build and run using Docker:

```bash
docker-compose up --build
```

## API Tools

The server exposes numerous tools organized by category:

### Projects
- `gitlab_list_projects` - List all accessible projects
- `gitlab_get_project` - Get project details
- `gitlab_create_project` - Create a new project
- `gitlab_update_project` - Update project settings
- `gitlab_delete_project` - Delete a project
- `gitlab_fork_project` - Fork a project
- `gitlab_star_project` / `gitlab_unstar_project` - Star/unstar projects
- `gitlab_archive_project` / `gitlab_unarchive_project` - Archive/unarchive projects

### Groups
- `gitlab_list_groups` - List all accessible groups
- `gitlab_get_group` - Get group details
- `gitlab_create_group` - Create a new group
- `gitlab_update_group` - Update group settings
- `gitlab_delete_group` - Delete a group

### Merge Requests
- `gitlab_list_merge_requests` - List merge requests
- `gitlab_get_merge_request` - Get merge request details
- `gitlab_create_merge_request` - Create a merge request
- `gitlab_update_merge_request` - Update a merge request
- `gitlab_accept_merge_request` - Merge a merge request
- `gitlab_merge_request_changes` - Get merge request changes
- `gitlab_merge_request_commits` - Get merge request commits

### Issues
- `gitlab_list_issues` - List issues
- `gitlab_get_issue` - Get issue details
- `gitlab_create_issue` - Create an issue
- `gitlab_update_issue` - Update an issue
- `gitlab_delete_issue` - Delete an issue

### Pipelines & Jobs
- `gitlab_list_pipelines` - List project pipelines
- `gitlab_get_pipeline` - Get pipeline details
- `gitlab_create_pipeline` - Create a new pipeline
- `gitlab_retry_pipeline` - Retry a pipeline
- `gitlab_cancel_pipeline` - Cancel a pipeline
- `gitlab_list_jobs` - List jobs
- `gitlab_get_job` - Get job details
- `gitlab_retry_job` - Retry a job
- `gitlab_cancel_job` - Cancel a job
- `gitlab_get_job_trace` - Get job logs

### Repository
- `gitlab_list_branches` - List branches
- `gitlab_get_branch` - Get branch details
- `gitlab_create_branch` - Create a branch
- `gitlab_delete_branch` - Delete a branch
- `gitlab_list_commits` - List commits
- `gitlab_get_commit` - Get commit details
- `gitlab_list_repository_tree` - List repository files
- `gitlab_get_file` - Get file content
- `gitlab_create_file` - Create a file
- `gitlab_update_file` - Update a file
- `gitlab_delete_file` - Delete a file

### Users
- `gitlab_list_users` - List users
- `gitlab_get_user` - Get user details
- `gitlab_get_current_user` - Get current authenticated user

### And many more...

## Development

### Running Tests

```bash
pytest
```

### Type Checking

```bash
mypy src/
```

### Linting

```bash
ruff check src/
```

## License

MIT License
