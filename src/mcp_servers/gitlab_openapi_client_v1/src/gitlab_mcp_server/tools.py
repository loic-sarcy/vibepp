"""MCP tools definitions for GitLab API endpoints."""

from __future__ import annotations

from typing import Any

from mcp.types import Tool


def _param(
    name: str,
    description: str,
    param_type: str = "string",
    required: bool = True,
    default: Any = None,
    enum: list[str] | None = None,
) -> dict[str, Any]:
    """Create a parameter definition for a tool.

    Args:
        name: Parameter name
        description: Parameter description
        param_type: JSON Schema type
        required: Whether the parameter is required
        default: Default value
        enum: Optional list of allowed values

    Returns:
        Parameter definition dict
    """
    param: dict[str, Any] = {
        "name": name,
        "description": description,
        "type": param_type,
        "required": required,
    }
    if default is not None:
        param["default"] = default
    if enum is not None:
        param["enum"] = enum
    return param


def create_tool_schema(
    name: str,
    description: str,
    properties: dict[str, Any],
    required: list[str] | None = None,
) -> Tool:
    """Create an MCP Tool with the given schema.

    Args:
        name: Tool name
        description: Tool description
        properties: JSON Schema properties
        required: List of required property names

    Returns:
        MCP Tool instance
    """
    input_schema: dict[str, Any] = {
        "type": "object",
        "properties": properties,
    }
    if required:
        input_schema["required"] = required

    return Tool(
        name=name,
        description=description,
        inputSchema=input_schema,
    )


# =============================================================================
# Project Tools
# =============================================================================

TOOL_LIST_PROJECTS = create_tool_schema(
    name="gitlab_list_projects",
    description="List all projects accessible by the authenticated user. Supports filtering and pagination.",
    properties={
        "search": {
            "type": "string",
            "description": "Search query to filter projects by name",
        },
        "owned": {
            "type": "boolean",
            "description": "Return only projects owned by the authenticated user",
            "default": False,
        },
        "membership": {
            "type": "boolean",
            "description": "Return only projects the user is a member of",
            "default": False,
        },
        "visibility": {
            "type": "string",
            "description": "Filter by visibility",
            "enum": ["public", "internal", "private"],
        },
        "page": {
            "type": "integer",
            "description": "Page number for pagination",
            "default": 1,
        },
        "per_page": {
            "type": "integer",
            "description": "Number of items per page (max 100)",
            "default": 20,
        },
    },
)

TOOL_GET_PROJECT = create_tool_schema(
    name="gitlab_get_project",
    description="Get details of a specific project by ID or URL-encoded path.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path (e.g., 'namespace/project')",
        },
    },
    required=["id"],
)

TOOL_CREATE_PROJECT = create_tool_schema(
    name="gitlab_create_project",
    description="Create a new project.",
    properties={
        "name": {
            "type": "string",
            "description": "Name of the project",
        },
        "path": {
            "type": "string",
            "description": "Repository path for the project",
        },
        "namespace_id": {
            "type": "integer",
            "description": "Namespace ID where the project will be created",
        },
        "description": {
            "type": "string",
            "description": "Project description",
        },
        "visibility": {
            "type": "string",
            "description": "Project visibility level",
            "enum": ["private", "internal", "public"],
            "default": "private",
        },
        "initialize_with_readme": {
            "type": "boolean",
            "description": "Initialize project with a README file",
            "default": False,
        },
    },
    required=["name"],
)

# =============================================================================
# Repository/Branches Tools
# =============================================================================

TOOL_LIST_BRANCHES = create_tool_schema(
    name="gitlab_list_branches",
    description="Get a list of repository branches from a project.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "search": {
            "type": "string",
            "description": "Search pattern for branch names",
        },
        "page": {
            "type": "integer",
            "description": "Page number",
            "default": 1,
        },
        "per_page": {
            "type": "integer",
            "description": "Items per page",
            "default": 20,
        },
    },
    required=["id"],
)

TOOL_GET_BRANCH = create_tool_schema(
    name="gitlab_get_branch",
    description="Get a single repository branch.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "branch": {
            "type": "string",
            "description": "Name of the branch",
        },
    },
    required=["id", "branch"],
)

TOOL_CREATE_BRANCH = create_tool_schema(
    name="gitlab_create_branch",
    description="Create a new branch in a repository.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "branch": {
            "type": "string",
            "description": "Name of the new branch",
        },
        "ref": {
            "type": "string",
            "description": "Source branch name or commit SHA",
        },
    },
    required=["id", "branch", "ref"],
)

TOOL_DELETE_BRANCH = create_tool_schema(
    name="gitlab_delete_branch",
    description="Delete a branch from a repository.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "branch": {
            "type": "string",
            "description": "Name of the branch to delete",
        },
    },
    required=["id", "branch"],
)

# =============================================================================
# Merge Request Tools
# =============================================================================

TOOL_LIST_MERGE_REQUESTS = create_tool_schema(
    name="gitlab_list_merge_requests",
    description="List merge requests for a project.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "state": {
            "type": "string",
            "description": "Filter by state",
            "enum": ["opened", "closed", "merged", "all"],
            "default": "all",
        },
        "scope": {
            "type": "string",
            "description": "Filter by scope",
            "enum": ["created_by_me", "assigned_to_me", "all"],
        },
        "source_branch": {
            "type": "string",
            "description": "Filter by source branch",
        },
        "target_branch": {
            "type": "string",
            "description": "Filter by target branch",
        },
        "page": {
            "type": "integer",
            "description": "Page number",
            "default": 1,
        },
        "per_page": {
            "type": "integer",
            "description": "Items per page",
            "default": 20,
        },
    },
    required=["id"],
)

TOOL_GET_MERGE_REQUEST = create_tool_schema(
    name="gitlab_get_merge_request",
    description="Get details of a specific merge request.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_CREATE_MERGE_REQUEST = create_tool_schema(
    name="gitlab_create_merge_request",
    description="Create a new merge request.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "source_branch": {
            "type": "string",
            "description": "Source branch name",
        },
        "target_branch": {
            "type": "string",
            "description": "Target branch name",
        },
        "title": {
            "type": "string",
            "description": "Merge request title",
        },
        "description": {
            "type": "string",
            "description": "Merge request description",
        },
        "assignee_id": {
            "type": "integer",
            "description": "Assignee user ID",
        },
        "remove_source_branch": {
            "type": "boolean",
            "description": "Remove source branch after merge",
            "default": False,
        },
    },
    required=["id", "source_branch", "target_branch", "title"],
)

TOOL_UPDATE_MERGE_REQUEST = create_tool_schema(
    name="gitlab_update_merge_request",
    description="Update an existing merge request.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
        "title": {
            "type": "string",
            "description": "New title",
        },
        "description": {
            "type": "string",
            "description": "New description",
        },
        "state_event": {
            "type": "string",
            "description": "State change event",
            "enum": ["close", "reopen"],
        },
        "target_branch": {
            "type": "string",
            "description": "New target branch",
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_ACCEPT_MERGE_REQUEST = create_tool_schema(
    name="gitlab_accept_merge_request",
    description="Accept and merge a merge request.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
        "merge_commit_message": {
            "type": "string",
            "description": "Custom merge commit message",
        },
        "squash": {
            "type": "boolean",
            "description": "Squash commits before merging",
            "default": False,
        },
        "should_remove_source_branch": {
            "type": "boolean",
            "description": "Remove source branch after merge",
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_DELETE_MERGE_REQUEST = create_tool_schema(
    name="gitlab_delete_merge_request",
    description="Delete a merge request. Only for administrators and project owners.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_MERGE_MERGE_REQUEST = create_tool_schema(
    name="gitlab_merge_merge_request",
    description="Accept and merge a merge request.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
        "merge_commit_message": {
            "type": "string",
            "description": "Custom merge commit message",
        },
        "squash_commit_message": {
            "type": "string",
            "description": "Custom squash commit message",
        },
        "squash": {
            "type": "boolean",
            "description": "If true, squash all commits into a single commit on merge",
        },
        "should_remove_source_branch": {
            "type": "boolean",
            "description": "If true, removes the source branch",
        },
        "sha": {
            "type": "string",
            "description": "If present, SHA must match the HEAD of the source branch",
        },
        "auto_merge": {
            "type": "boolean",
            "description": "If true, the merge request merges when the pipeline succeeds",
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_GET_MERGE_REQUEST_PARTICIPANTS = create_tool_schema(
    name="gitlab_get_merge_request_participants",
    description="Get a list of merge request participants.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_GET_MERGE_REQUEST_REVIEWERS = create_tool_schema(
    name="gitlab_get_merge_request_reviewers",
    description="Get a list of merge request reviewers.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_GET_MERGE_REQUEST_COMMITS = create_tool_schema(
    name="gitlab_get_merge_request_commits",
    description="Get a list of merge request commits.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_LIST_MERGE_REQUEST_DIFFS = create_tool_schema(
    name="gitlab_list_merge_request_diffs",
    description="List diffs of the files changed in a merge request.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
        "page": {
            "type": "integer",
            "description": "Page number",
            "default": 1,
        },
        "per_page": {
            "type": "integer",
            "description": "Number of items per page",
            "default": 20,
        },
        "unidiff": {
            "type": "boolean",
            "description": "Present diffs in the unified diff format",
            "default": False,
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_GET_MERGE_REQUEST_CHANGES = create_tool_schema(
    name="gitlab_get_merge_request_changes",
    description="Get information about a merge request including its files and changes. Deprecated in GitLab 15.7.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
        "access_raw_diffs": {
            "type": "boolean",
            "description": "Retrieve change diffs through Gitaly",
        },
        "unidiff": {
            "type": "boolean",
            "description": "Present change diffs in the unified diff format",
            "default": False,
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_LIST_MERGE_REQUEST_PIPELINES = create_tool_schema(
    name="gitlab_list_merge_request_pipelines",
    description="Get a list of merge request pipelines.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_CREATE_MERGE_REQUEST_PIPELINE = create_tool_schema(
    name="gitlab_create_merge_request_pipeline",
    description="Create a new pipeline for a merge request.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_REBASE_MERGE_REQUEST = create_tool_schema(
    name="gitlab_rebase_merge_request",
    description="Automatically rebase the source_branch of the merge request against its target_branch.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
        "skip_ci": {
            "type": "boolean",
            "description": "Set to true to skip creating a CI pipeline",
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_CANCEL_MERGE_WHEN_PIPELINE_SUCCEEDS = create_tool_schema(
    name="gitlab_cancel_merge_when_pipeline_succeeds",
    description="Cancel merge when pipeline succeeds for a merge request.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_MERGE_TO_DEFAULT_MERGE_REF_PATH = create_tool_schema(
    name="gitlab_merge_to_default_merge_ref_path",
    description="Merge the changes between MR source and target branches into refs/merge-requests/:iid/merge ref.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_GET_MERGE_REQUEST_DEPENDENCIES = create_tool_schema(
    name="gitlab_get_merge_request_dependencies",
    description="Get all merge request dependencies blocking this merge request.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_CREATE_MERGE_REQUEST_DEPENDENCY = create_tool_schema(
    name="gitlab_create_merge_request_dependency",
    description="Create a merge request dependency.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
        "blocking_merge_request_id": {
            "type": "integer",
            "description": "Internal ID of the blocking merge request",
        },
    },
    required=["id", "merge_request_iid", "blocking_merge_request_id"],
)

TOOL_DELETE_MERGE_REQUEST_DEPENDENCY = create_tool_schema(
    name="gitlab_delete_merge_request_dependency",
    description="Delete a merge request dependency.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
        "block_id": {
            "type": "integer",
            "description": "ID of the block",
        },
    },
    required=["id", "merge_request_iid", "block_id"],
)

TOOL_GET_MERGE_REQUEST_BLOCKEES = create_tool_schema(
    name="gitlab_get_merge_request_blockees",
    description="Get merge requests blocked by the current merge request.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_LIST_ISSUES_THAT_CLOSE_ON_MERGE = create_tool_schema(
    name="gitlab_list_issues_that_close_on_merge",
    description="Get all the issues that would close by merging the provided merge request.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_LIST_RELATED_ISSUES = create_tool_schema(
    name="gitlab_list_related_issues",
    description="Get all the related issues from title, description, commit messages, comments, and discussions.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_SUBSCRIBE_TO_MERGE_REQUEST = create_tool_schema(
    name="gitlab_subscribe_to_merge_request",
    description="Subscribes the authenticated user to a merge request to receive notification.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_UNSUBSCRIBE_FROM_MERGE_REQUEST = create_tool_schema(
    name="gitlab_unsubscribe_from_merge_request",
    description="Unsubscribes the authenticated user from a merge request.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_CREATE_TODO_FOR_MERGE_REQUEST = create_tool_schema(
    name="gitlab_create_todo_for_merge_request",
    description="Manually creates a to-do item for the current user on a merge request.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_SET_TIME_ESTIMATE_FOR_MERGE_REQUEST = create_tool_schema(
    name="gitlab_set_time_estimate_for_merge_request",
    description="Sets an estimated time of work for this merge request.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
        "duration": {
            "type": "string",
            "description": "Duration in human format, such as 3h30m",
        },
    },
    required=["id", "merge_request_iid", "duration"],
)

TOOL_RESET_TIME_ESTIMATE_FOR_MERGE_REQUEST = create_tool_schema(
    name="gitlab_reset_time_estimate_for_merge_request",
    description="Resets the estimated time for this merge request to 0 seconds.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_ADD_SPENT_TIME_FOR_MERGE_REQUEST = create_tool_schema(
    name="gitlab_add_spent_time_for_merge_request",
    description="Adds spent time for this merge request.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
        "duration": {
            "type": "string",
            "description": "Duration in human format, such as 3h30m",
        },
        "summary": {
            "type": "string",
            "description": "Summary of how the time was spent",
        },
    },
    required=["id", "merge_request_iid", "duration"],
)

TOOL_RESET_SPENT_TIME_FOR_MERGE_REQUEST = create_tool_schema(
    name="gitlab_reset_spent_time_for_merge_request",
    description="Resets the total spent time for this merge request to 0 seconds.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_GET_TIME_TRACKING_STATS_FOR_MERGE_REQUEST = create_tool_schema(
    name="gitlab_get_time_tracking_stats_for_merge_request",
    description="Get time tracking statistics for a merge request.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_GET_MERGE_REQUEST_DIFF_VERSIONS = create_tool_schema(
    name="gitlab_get_merge_request_diff_versions",
    description="Get a list of merge request diff versions.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_GET_SINGLE_MERGE_REQUEST_DIFF_VERSION = create_tool_schema(
    name="gitlab_get_single_merge_request_diff_version",
    description="Get a single merge request diff version.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
        "version_id": {
            "type": "integer",
            "description": "ID of the merge request diff version",
        },
        "unidiff": {
            "type": "boolean",
            "description": "Present diffs in the unified diff format",
            "default": False,
        },
    },
    required=["id", "merge_request_iid", "version_id"],
)

# =============================================================================
# Merge Request Notes (Comments) Tools
# =============================================================================

TOOL_LIST_MERGE_REQUEST_NOTES = create_tool_schema(
    name="gitlab_list_merge_request_notes",
    description="Get a list of all notes (comments) for a single merge request.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
        "sort": {
            "type": "string",
            "description": "Return notes sorted in 'asc' or 'desc' order",
            "enum": ["asc", "desc"],
            "default": "desc",
        },
        "order_by": {
            "type": "string",
            "description": "Return notes ordered by 'created_at' or 'updated_at' fields",
            "enum": ["created_at", "updated_at"],
            "default": "created_at",
        },
        "per_page": {
            "type": "integer",
            "description": "Items per page",
            "default": 20,
        },
        "page": {
            "type": "integer",
            "description": "Page number",
            "default": 1,
        },
    },
    required=["id", "merge_request_iid"],
)

TOOL_GET_MERGE_REQUEST_NOTE = create_tool_schema(
    name="gitlab_get_merge_request_note",
    description="Returns a single note for a given merge request.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
        "note_id": {
            "type": "integer",
            "description": "ID of the merge request note",
        },
    },
    required=["id", "merge_request_iid", "note_id"],
)

TOOL_CREATE_MERGE_REQUEST_NOTE = create_tool_schema(
    name="gitlab_create_merge_request_note",
    description="Create a new note (comment) for a single merge request. If you create a note where the body only contains an Award Emoji, GitLab returns this object.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
        "body": {
            "type": "string",
            "description": "The content of the note. Limited to 1,000,000 characters.",
        },
        "internal": {
            "type": "boolean",
            "description": "If true, the note is marked as internal (GitLab Premium feature)",
            "default": False,
        },
        "merge_request_diff_head_sha": {
            "type": "string",
            "description": "Required for creating a position-specific note. SHA referencing the commit to start this note from.",
        },
        "created_at": {
            "type": "string",
            "description": "Date time string, ISO 8601 formatted. Only available for administrators and project/group owners when creating notes.",
        },
    },
    required=["id", "merge_request_iid", "body"],
)

TOOL_UPDATE_MERGE_REQUEST_NOTE = create_tool_schema(
    name="gitlab_update_merge_request_note",
    description="Modify an existing note of a merge request.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
        "note_id": {
            "type": "integer",
            "description": "ID of the note to modify",
        },
        "body": {
            "type": "string",
            "description": "The updated content of the note. Limited to 1,000,000 characters.",
        },
    },
    required=["id", "merge_request_iid", "note_id", "body"],
)

TOOL_DELETE_MERGE_REQUEST_NOTE = create_tool_schema(
    name="gitlab_delete_merge_request_note",
    description="Delete an existing note of a merge request.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "merge_request_iid": {
            "type": "integer",
            "description": "Internal ID of the merge request",
        },
        "note_id": {
            "type": "integer",
            "description": "ID of the note to delete",
        },
    },
    required=["id", "merge_request_iid", "note_id"],
)

# =============================================================================
# Issue Tools
# =============================================================================

TOOL_LIST_ISSUES = create_tool_schema(
    name="gitlab_list_issues",
    description="List issues for a project.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "state": {
            "type": "string",
            "description": "Filter by state",
            "enum": ["opened", "closed", "all"],
            "default": "all",
        },
        "labels": {
            "type": "string",
            "description": "Comma-separated list of label names",
        },
        "assignee_id": {
            "type": "integer",
            "description": "Filter by assignee user ID",
        },
        "search": {
            "type": "string",
            "description": "Search query for title and description",
        },
        "page": {
            "type": "integer",
            "description": "Page number",
            "default": 1,
        },
        "per_page": {
            "type": "integer",
            "description": "Items per page",
            "default": 20,
        },
    },
    required=["id"],
)

TOOL_GET_ISSUE = create_tool_schema(
    name="gitlab_get_issue",
    description="Get details of a specific issue.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "issue_iid": {
            "type": "integer",
            "description": "Internal ID of the issue",
        },
    },
    required=["id", "issue_iid"],
)

TOOL_CREATE_ISSUE = create_tool_schema(
    name="gitlab_create_issue",
    description="Create a new issue.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "title": {
            "type": "string",
            "description": "Issue title",
        },
        "description": {
            "type": "string",
            "description": "Issue description (Markdown supported)",
        },
        "labels": {
            "type": "string",
            "description": "Comma-separated list of label names",
        },
        "assignee_ids": {
            "type": "array",
            "items": {"type": "integer"},
            "description": "List of assignee user IDs",
        },
        "milestone_id": {
            "type": "integer",
            "description": "Milestone ID",
        },
    },
    required=["id", "title"],
)

TOOL_UPDATE_ISSUE = create_tool_schema(
    name="gitlab_update_issue",
    description="Update an existing issue.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "issue_iid": {
            "type": "integer",
            "description": "Internal ID of the issue",
        },
        "title": {
            "type": "string",
            "description": "New title",
        },
        "description": {
            "type": "string",
            "description": "New description",
        },
        "state_event": {
            "type": "string",
            "description": "State change event",
            "enum": ["close", "reopen"],
        },
        "labels": {
            "type": "string",
            "description": "Comma-separated list of label names",
        },
    },
    required=["id", "issue_iid"],
)

# =============================================================================
# Pipeline & Jobs Tools
# =============================================================================

TOOL_LIST_PIPELINES = create_tool_schema(
    name="gitlab_list_pipelines",
    description="List pipelines for a project.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "status": {
            "type": "string",
            "description": "Filter by status",
            "enum": ["created", "waiting_for_resource", "preparing", "pending", 
                     "running", "success", "failed", "canceled", "skipped", "manual", "scheduled"],
        },
        "ref": {
            "type": "string",
            "description": "Filter by branch/tag name",
        },
        "page": {
            "type": "integer",
            "description": "Page number",
            "default": 1,
        },
        "per_page": {
            "type": "integer",
            "description": "Items per page",
            "default": 20,
        },
    },
    required=["id"],
)

TOOL_GET_PIPELINE = create_tool_schema(
    name="gitlab_get_pipeline",
    description="Get details of a specific pipeline.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "pipeline_id": {
            "type": "integer",
            "description": "Pipeline ID",
        },
    },
    required=["id", "pipeline_id"],
)

TOOL_CREATE_PIPELINE = create_tool_schema(
    name="gitlab_create_pipeline",
    description="Create a new pipeline.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "ref": {
            "type": "string",
            "description": "Branch or tag name to run the pipeline for",
        },
        "variables": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "key": {"type": "string"},
                    "value": {"type": "string"},
                },
            },
            "description": "Pipeline variables",
        },
    },
    required=["id", "ref"],
)

TOOL_RETRY_PIPELINE = create_tool_schema(
    name="gitlab_retry_pipeline",
    description="Retry a failed or canceled pipeline.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "pipeline_id": {
            "type": "integer",
            "description": "Pipeline ID",
        },
    },
    required=["id", "pipeline_id"],
)

TOOL_CANCEL_PIPELINE = create_tool_schema(
    name="gitlab_cancel_pipeline",
    description="Cancel a running pipeline.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "pipeline_id": {
            "type": "integer",
            "description": "Pipeline ID",
        },
    },
    required=["id", "pipeline_id"],
)

TOOL_LIST_JOBS = create_tool_schema(
    name="gitlab_list_jobs",
    description="List jobs for a project.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "scope": {
            "type": "array",
            "items": {"type": "string"},
            "description": "Filter by job status",
        },
        "page": {
            "type": "integer",
            "description": "Page number",
            "default": 1,
        },
        "per_page": {
            "type": "integer",
            "description": "Items per page",
            "default": 20,
        },
    },
    required=["id"],
)

TOOL_GET_JOB = create_tool_schema(
    name="gitlab_get_job",
    description="Get details of a specific job.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "job_id": {
            "type": "integer",
            "description": "Job ID",
        },
    },
    required=["id", "job_id"],
)

TOOL_RETRY_JOB = create_tool_schema(
    name="gitlab_retry_job",
    description="Retry a job.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "job_id": {
            "type": "integer",
            "description": "Job ID",
        },
    },
    required=["id", "job_id"],
)

TOOL_PLAY_JOB = create_tool_schema(
    name="gitlab_play_job",
    description="Trigger a manual job.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "job_id": {
            "type": "integer",
            "description": "Job ID",
        },
    },
    required=["id", "job_id"],
)

# =============================================================================
# Repository Files Tools
# =============================================================================

TOOL_GET_FILE = create_tool_schema(
    name="gitlab_get_file",
    description="Get file content from a repository.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "file_path": {
            "type": "string",
            "description": "URL-encoded path to the file",
        },
        "ref": {
            "type": "string",
            "description": "Branch, tag, or commit reference",
            "default": "main",
        },
    },
    required=["id", "file_path"],
)

TOOL_CREATE_FILE = create_tool_schema(
    name="gitlab_create_file",
    description="Create a new file in a repository.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "file_path": {
            "type": "string",
            "description": "Path for the new file",
        },
        "branch": {
            "type": "string",
            "description": "Target branch name",
        },
        "content": {
            "type": "string",
            "description": "File content",
        },
        "commit_message": {
            "type": "string",
            "description": "Commit message",
        },
        "author_email": {
            "type": "string",
            "description": "Author email for the commit",
        },
        "author_name": {
            "type": "string",
            "description": "Author name for the commit",
        },
    },
    required=["id", "file_path", "branch", "content", "commit_message"],
)

TOOL_UPDATE_FILE = create_tool_schema(
    name="gitlab_update_file",
    description="Update an existing file in a repository.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "file_path": {
            "type": "string",
            "description": "Path to the file",
        },
        "branch": {
            "type": "string",
            "description": "Target branch name",
        },
        "content": {
            "type": "string",
            "description": "New file content",
        },
        "commit_message": {
            "type": "string",
            "description": "Commit message",
        },
    },
    required=["id", "file_path", "branch", "content", "commit_message"],
)

TOOL_DELETE_FILE = create_tool_schema(
    name="gitlab_delete_file",
    description="Delete a file from a repository.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "file_path": {
            "type": "string",
            "description": "Path to the file",
        },
        "branch": {
            "type": "string",
            "description": "Target branch name",
        },
        "commit_message": {
            "type": "string",
            "description": "Commit message",
        },
    },
    required=["id", "file_path", "branch", "commit_message"],
)

# =============================================================================
# Groups Tools
# =============================================================================

TOOL_LIST_GROUPS = create_tool_schema(
    name="gitlab_list_groups",
    description="List groups accessible by the authenticated user.",
    properties={
        "search": {
            "type": "string",
            "description": "Search query to filter groups",
        },
        "owned": {
            "type": "boolean",
            "description": "Return only groups owned by the user",
            "default": False,
        },
        "page": {
            "type": "integer",
            "description": "Page number",
            "default": 1,
        },
        "per_page": {
            "type": "integer",
            "description": "Items per page",
            "default": 20,
        },
    },
)

TOOL_GET_GROUP = create_tool_schema(
    name="gitlab_get_group",
    description="Get details of a specific group.",
    properties={
        "id": {
            "type": "string",
            "description": "Group ID or URL-encoded path",
        },
    },
    required=["id"],
)

# =============================================================================
# Users Tools
# =============================================================================

TOOL_GET_CURRENT_USER = create_tool_schema(
    name="gitlab_get_current_user",
    description="Get details of the currently authenticated user.",
    properties={},
)

TOOL_LIST_USERS = create_tool_schema(
    name="gitlab_list_users",
    description="List users (admin only for full list).",
    properties={
        "search": {
            "type": "string",
            "description": "Search query for username, name, or email",
        },
        "username": {
            "type": "string",
            "description": "Filter by exact username",
        },
        "page": {
            "type": "integer",
            "description": "Page number",
            "default": 1,
        },
        "per_page": {
            "type": "integer",
            "description": "Items per page",
            "default": 20,
        },
    },
)

# =============================================================================
# CI/CD Variables Tools
# =============================================================================

TOOL_LIST_PROJECT_VARIABLES = create_tool_schema(
    name="gitlab_list_project_variables",
    description="List CI/CD variables for a project.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "page": {
            "type": "integer",
            "description": "Page number",
            "default": 1,
        },
        "per_page": {
            "type": "integer",
            "description": "Items per page",
            "default": 20,
        },
    },
    required=["id"],
)

TOOL_CREATE_PROJECT_VARIABLE = create_tool_schema(
    name="gitlab_create_project_variable",
    description="Create a new CI/CD variable for a project.",
    properties={
        "id": {
            "type": "string",
            "description": "Project ID or URL-encoded path",
        },
        "key": {
            "type": "string",
            "description": "Variable key (name)",
        },
        "value": {
            "type": "string",
            "description": "Variable value",
        },
        "protected": {
            "type": "boolean",
            "description": "Whether the variable is protected",
            "default": False,
        },
        "masked": {
            "type": "boolean",
            "description": "Whether the variable is masked in logs",
            "default": False,
        },
        "environment_scope": {
            "type": "string",
            "description": "Environment scope",
            "default": "*",
        },
    },
    required=["id", "key", "value"],
)

# =============================================================================
# Metadata Tools
# =============================================================================

TOOL_GET_VERSION = create_tool_schema(
    name="gitlab_get_version",
    description="Get GitLab instance version information.",
    properties={},
)

TOOL_GET_METADATA = create_tool_schema(
    name="gitlab_get_metadata",
    description="Get GitLab instance metadata including version and enterprise status.",
    properties={},
)

# =============================================================================
# All Tools Collection
# =============================================================================

ALL_TOOLS: list[Tool] = [
    # Projects
    TOOL_LIST_PROJECTS,
    TOOL_GET_PROJECT,
    TOOL_CREATE_PROJECT,
    # Branches
    TOOL_LIST_BRANCHES,
    TOOL_GET_BRANCH,
    TOOL_CREATE_BRANCH,
    TOOL_DELETE_BRANCH,
    # Merge Requests - Core Operations
    TOOL_LIST_MERGE_REQUESTS,
    TOOL_GET_MERGE_REQUEST,
    TOOL_CREATE_MERGE_REQUEST,
    TOOL_UPDATE_MERGE_REQUEST,
    TOOL_ACCEPT_MERGE_REQUEST,
    TOOL_DELETE_MERGE_REQUEST,
    TOOL_MERGE_MERGE_REQUEST,
    # Merge Requests - Participants & Review
    TOOL_GET_MERGE_REQUEST_PARTICIPANTS,
    TOOL_GET_MERGE_REQUEST_REVIEWERS,
    # Merge Requests - Commits & Changes
    TOOL_GET_MERGE_REQUEST_COMMITS,
    TOOL_LIST_MERGE_REQUEST_DIFFS,
    TOOL_GET_MERGE_REQUEST_CHANGES,
    # Merge Requests - Pipelines
    TOOL_LIST_MERGE_REQUEST_PIPELINES,
    TOOL_CREATE_MERGE_REQUEST_PIPELINE,
    # Merge Requests - Operations
    TOOL_REBASE_MERGE_REQUEST,
    TOOL_CANCEL_MERGE_WHEN_PIPELINE_SUCCEEDS,
    TOOL_MERGE_TO_DEFAULT_MERGE_REF_PATH,
    # Merge Requests - Dependencies
    TOOL_GET_MERGE_REQUEST_DEPENDENCIES,
    TOOL_CREATE_MERGE_REQUEST_DEPENDENCY,
    TOOL_DELETE_MERGE_REQUEST_DEPENDENCY,
    TOOL_GET_MERGE_REQUEST_BLOCKEES,
    # Merge Requests - Related Issues
    TOOL_LIST_ISSUES_THAT_CLOSE_ON_MERGE,
    TOOL_LIST_RELATED_ISSUES,
    # Merge Requests - Subscriptions
    TOOL_SUBSCRIBE_TO_MERGE_REQUEST,
    TOOL_UNSUBSCRIBE_FROM_MERGE_REQUEST,
    TOOL_CREATE_TODO_FOR_MERGE_REQUEST,
    # Merge Requests - Time Tracking
    TOOL_SET_TIME_ESTIMATE_FOR_MERGE_REQUEST,
    TOOL_RESET_TIME_ESTIMATE_FOR_MERGE_REQUEST,
    TOOL_ADD_SPENT_TIME_FOR_MERGE_REQUEST,
    TOOL_RESET_SPENT_TIME_FOR_MERGE_REQUEST,
    TOOL_GET_TIME_TRACKING_STATS_FOR_MERGE_REQUEST,
    # Merge Requests - Diff Versions
    TOOL_GET_MERGE_REQUEST_DIFF_VERSIONS,
    TOOL_GET_SINGLE_MERGE_REQUEST_DIFF_VERSION,
    # Merge Request Notes (Comments)
    TOOL_LIST_MERGE_REQUEST_NOTES,
    TOOL_GET_MERGE_REQUEST_NOTE,
    TOOL_CREATE_MERGE_REQUEST_NOTE,
    TOOL_UPDATE_MERGE_REQUEST_NOTE,
    TOOL_DELETE_MERGE_REQUEST_NOTE,
    # Issues
    TOOL_LIST_ISSUES,
    TOOL_GET_ISSUE,
    TOOL_CREATE_ISSUE,
    TOOL_UPDATE_ISSUE,
    # Pipelines
    TOOL_LIST_PIPELINES,
    TOOL_GET_PIPELINE,
    TOOL_CREATE_PIPELINE,
    TOOL_RETRY_PIPELINE,
    TOOL_CANCEL_PIPELINE,
    # Jobs
    TOOL_LIST_JOBS,
    TOOL_GET_JOB,
    TOOL_RETRY_JOB,
    TOOL_PLAY_JOB,
    # Repository Files
    TOOL_GET_FILE,
    TOOL_CREATE_FILE,
    TOOL_UPDATE_FILE,
    TOOL_DELETE_FILE,
    # Groups
    TOOL_LIST_GROUPS,
    TOOL_GET_GROUP,
    # Users
    TOOL_GET_CURRENT_USER,
    TOOL_LIST_USERS,
    # CI/CD Variables
    TOOL_LIST_PROJECT_VARIABLES,
    TOOL_CREATE_PROJECT_VARIABLE,
    # Metadata
    TOOL_GET_VERSION,
    TOOL_GET_METADATA,
]
