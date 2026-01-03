"""MCP tools definitions for GitLab REST API using python-gitlab."""

from __future__ import annotations

from mcp.types import Tool


def create_tool(
    name: str,
    description: str,
    properties: dict,
    required: list[str] | None = None,
) -> Tool:
    """Create an MCP Tool with the given schema."""
    schema = {"type": "object", "properties": properties}
    if required:
        schema["required"] = required
    return Tool(name=name, description=description, inputSchema=schema)


# =============================================================================
# Project Tools
# =============================================================================

TOOL_LIST_PROJECTS = create_tool(
    "gitlab_list_projects",
    "List all projects accessible by the authenticated user",
    {
        "search": {"type": "string", "description": "Search query"},
        "owned": {"type": "boolean", "description": "Only owned projects"},
        "membership": {"type": "boolean", "description": "Only member projects"},
        "visibility": {"type": "string", "enum": ["public", "internal", "private"]},
        "archived": {"type": "boolean", "description": "Filter archived projects"},
        "order_by": {"type": "string", "enum": ["id", "name", "path", "created_at", "updated_at"]},
        "sort": {"type": "string", "enum": ["asc", "desc"]},
        "per_page": {"type": "integer", "default": 20},
        "page": {"type": "integer", "default": 1},
    },
)

TOOL_GET_PROJECT = create_tool(
    "gitlab_get_project",
    "Get details of a specific project",
    {"id": {"type": "string", "description": "Project ID or path (namespace/project)"}},
    ["id"],
)

TOOL_CREATE_PROJECT = create_tool(
    "gitlab_create_project",
    "Create a new project",
    {
        "name": {"type": "string", "description": "Project name"},
        "path": {"type": "string", "description": "Repository path"},
        "namespace_id": {"type": "integer", "description": "Namespace/group ID"},
        "description": {"type": "string"},
        "visibility": {"type": "string", "enum": ["private", "internal", "public"]},
        "initialize_with_readme": {"type": "boolean"},
    },
    ["name"],
)

TOOL_UPDATE_PROJECT = create_tool(
    "gitlab_update_project",
    "Update project settings",
    {
        "id": {"type": "string", "description": "Project ID or path"},
        "name": {"type": "string"},
        "description": {"type": "string"},
        "visibility": {"type": "string", "enum": ["private", "internal", "public"]},
        "default_branch": {"type": "string"},
    },
    ["id"],
)

TOOL_DELETE_PROJECT = create_tool(
    "gitlab_delete_project",
    "Delete a project",
    {"id": {"type": "string", "description": "Project ID or path"}},
    ["id"],
)

TOOL_FORK_PROJECT = create_tool(
    "gitlab_fork_project",
    "Fork a project",
    {
        "id": {"type": "string", "description": "Project ID or path"},
        "namespace": {"type": "string", "description": "Target namespace"},
    },
    ["id"],
)

TOOL_STAR_PROJECT = create_tool(
    "gitlab_star_project",
    "Star a project",
    {"id": {"type": "string", "description": "Project ID or path"}},
    ["id"],
)

TOOL_UNSTAR_PROJECT = create_tool(
    "gitlab_unstar_project",
    "Unstar a project",
    {"id": {"type": "string", "description": "Project ID or path"}},
    ["id"],
)

TOOL_ARCHIVE_PROJECT = create_tool(
    "gitlab_archive_project",
    "Archive a project",
    {"id": {"type": "string", "description": "Project ID or path"}},
    ["id"],
)

TOOL_UNARCHIVE_PROJECT = create_tool(
    "gitlab_unarchive_project",
    "Unarchive a project",
    {"id": {"type": "string", "description": "Project ID or path"}},
    ["id"],
)

# =============================================================================
# Group Tools
# =============================================================================

TOOL_LIST_GROUPS = create_tool(
    "gitlab_list_groups",
    "List all groups",
    {
        "search": {"type": "string"},
        "owned": {"type": "boolean"},
        "order_by": {"type": "string", "enum": ["name", "path", "id"]},
        "sort": {"type": "string", "enum": ["asc", "desc"]},
        "per_page": {"type": "integer", "default": 20},
        "page": {"type": "integer", "default": 1},
    },
)

TOOL_GET_GROUP = create_tool(
    "gitlab_get_group",
    "Get group details",
    {"id": {"type": "string", "description": "Group ID or path"}},
    ["id"],
)

TOOL_CREATE_GROUP = create_tool(
    "gitlab_create_group",
    "Create a new group",
    {
        "name": {"type": "string"},
        "path": {"type": "string"},
        "description": {"type": "string"},
        "visibility": {"type": "string", "enum": ["private", "internal", "public"]},
        "parent_id": {"type": "integer", "description": "Parent group ID for subgroup"},
    },
    ["name", "path"],
)

TOOL_UPDATE_GROUP = create_tool(
    "gitlab_update_group",
    "Update group settings",
    {
        "id": {"type": "string"},
        "name": {"type": "string"},
        "description": {"type": "string"},
        "visibility": {"type": "string", "enum": ["private", "internal", "public"]},
    },
    ["id"],
)

TOOL_DELETE_GROUP = create_tool(
    "gitlab_delete_group",
    "Delete a group",
    {"id": {"type": "string"}},
    ["id"],
)

TOOL_LIST_GROUP_MEMBERS = create_tool(
    "gitlab_list_group_members",
    "List group members",
    {
        "id": {"type": "string", "description": "Group ID or path"},
        "query": {"type": "string", "description": "Search query"},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id"],
)

TOOL_ADD_GROUP_MEMBER = create_tool(
    "gitlab_add_group_member",
    "Add a member to a group",
    {
        "id": {"type": "string", "description": "Group ID or path"},
        "user_id": {"type": "integer"},
        "access_level": {"type": "integer", "description": "10=Guest,20=Reporter,30=Developer,40=Maintainer,50=Owner"},
    },
    ["id", "user_id", "access_level"],
)

# =============================================================================
# Merge Request Tools
# =============================================================================

TOOL_LIST_MERGE_REQUESTS = create_tool(
    "gitlab_list_merge_requests",
    "List merge requests for a project",
    {
        "id": {"type": "string", "description": "Project ID or path"},
        "state": {"type": "string", "enum": ["opened", "closed", "merged", "all"]},
        "order_by": {"type": "string", "enum": ["created_at", "updated_at"]},
        "sort": {"type": "string", "enum": ["asc", "desc"]},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id"],
)

TOOL_GET_MERGE_REQUEST = create_tool(
    "gitlab_get_merge_request",
    "Get merge request details",
    {
        "id": {"type": "string", "description": "Project ID or path"},
        "mr_iid": {"type": "integer", "description": "Merge request IID"},
    },
    ["id", "mr_iid"],
)

TOOL_CREATE_MERGE_REQUEST = create_tool(
    "gitlab_create_merge_request",
    "Create a merge request",
    {
        "id": {"type": "string", "description": "Project ID or path"},
        "source_branch": {"type": "string"},
        "target_branch": {"type": "string"},
        "title": {"type": "string"},
        "description": {"type": "string"},
        "assignee_id": {"type": "integer"},
        "labels": {"type": "array", "items": {"type": "string"}},
    },
    ["id", "source_branch", "target_branch", "title"],
)

TOOL_UPDATE_MERGE_REQUEST = create_tool(
    "gitlab_update_merge_request",
    "Update a merge request",
    {
        "id": {"type": "string"},
        "mr_iid": {"type": "integer"},
        "title": {"type": "string"},
        "description": {"type": "string"},
        "state_event": {"type": "string", "enum": ["close", "reopen"]},
        "labels": {"type": "array", "items": {"type": "string"}},
    },
    ["id", "mr_iid"],
)

TOOL_ACCEPT_MERGE_REQUEST = create_tool(
    "gitlab_accept_merge_request",
    "Merge a merge request",
    {
        "id": {"type": "string"},
        "mr_iid": {"type": "integer"},
        "merge_commit_message": {"type": "string"},
        "squash": {"type": "boolean"},
        "should_remove_source_branch": {"type": "boolean"},
    },
    ["id", "mr_iid"],
)

TOOL_MR_CHANGES = create_tool(
    "gitlab_merge_request_changes",
    "Get merge request changes/diff",
    {"id": {"type": "string"}, "mr_iid": {"type": "integer"}},
    ["id", "mr_iid"],
)

TOOL_MR_COMMITS = create_tool(
    "gitlab_merge_request_commits",
    "Get merge request commits",
    {"id": {"type": "string"}, "mr_iid": {"type": "integer"}},
    ["id", "mr_iid"],
)

TOOL_MR_APPROVE = create_tool(
    "gitlab_approve_merge_request",
    "Approve a merge request",
    {"id": {"type": "string"}, "mr_iid": {"type": "integer"}},
    ["id", "mr_iid"],
)

TOOL_LIST_MR_NOTES = create_tool(
    "gitlab_list_merge_request_notes",
    "List comments/notes on a merge request",
    {
        "id": {"type": "string", "description": "Project ID or path"},
        "mr_iid": {"type": "integer", "description": "Merge request IID"},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id", "mr_iid"],
)

TOOL_CREATE_MR_NOTE = create_tool(
    "gitlab_create_merge_request_note",
    "Add a comment/note to a merge request",
    {
        "id": {"type": "string", "description": "Project ID or path"},
        "mr_iid": {"type": "integer", "description": "Merge request IID"},
        "body": {"type": "string", "description": "Comment text (supports Markdown)"},
    },
    ["id", "mr_iid", "body"],
)

TOOL_UPDATE_MR_NOTE = create_tool(
    "gitlab_update_merge_request_note",
    "Update a comment/note on a merge request",
    {
        "id": {"type": "string"},
        "mr_iid": {"type": "integer"},
        "note_id": {"type": "integer", "description": "Note ID"},
        "body": {"type": "string", "description": "New comment text"},
    },
    ["id", "mr_iid", "note_id", "body"],
)

TOOL_DELETE_MR_NOTE = create_tool(
    "gitlab_delete_merge_request_note",
    "Delete a comment/note from a merge request",
    {
        "id": {"type": "string"},
        "mr_iid": {"type": "integer"},
        "note_id": {"type": "integer"},
    },
    ["id", "mr_iid", "note_id"],
)

# =============================================================================
# Issue Tools
# =============================================================================

TOOL_LIST_ISSUES = create_tool(
    "gitlab_list_issues",
    "List issues for a project",
    {
        "id": {"type": "string", "description": "Project ID or path"},
        "state": {"type": "string", "enum": ["opened", "closed", "all"]},
        "labels": {"type": "array", "items": {"type": "string"}},
        "milestone": {"type": "string"},
        "order_by": {"type": "string", "enum": ["created_at", "updated_at"]},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id"],
)

TOOL_GET_ISSUE = create_tool(
    "gitlab_get_issue",
    "Get issue details",
    {"id": {"type": "string"}, "issue_iid": {"type": "integer"}},
    ["id", "issue_iid"],
)

TOOL_CREATE_ISSUE = create_tool(
    "gitlab_create_issue",
    "Create an issue",
    {
        "id": {"type": "string"},
        "title": {"type": "string"},
        "description": {"type": "string"},
        "assignee_ids": {"type": "array", "items": {"type": "integer"}},
        "labels": {"type": "array", "items": {"type": "string"}},
        "milestone_id": {"type": "integer"},
    },
    ["id", "title"],
)

TOOL_UPDATE_ISSUE = create_tool(
    "gitlab_update_issue",
    "Update an issue",
    {
        "id": {"type": "string"},
        "issue_iid": {"type": "integer"},
        "title": {"type": "string"},
        "description": {"type": "string"},
        "state_event": {"type": "string", "enum": ["close", "reopen"]},
        "labels": {"type": "array", "items": {"type": "string"}},
    },
    ["id", "issue_iid"],
)

TOOL_DELETE_ISSUE = create_tool(
    "gitlab_delete_issue",
    "Delete an issue",
    {"id": {"type": "string"}, "issue_iid": {"type": "integer"}},
    ["id", "issue_iid"],
)

TOOL_LIST_ISSUE_NOTES = create_tool(
    "gitlab_list_issue_notes",
    "List comments/notes on an issue",
    {
        "id": {"type": "string"},
        "issue_iid": {"type": "integer"},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id", "issue_iid"],
)

TOOL_CREATE_ISSUE_NOTE = create_tool(
    "gitlab_create_issue_note",
    "Add a comment/note to an issue",
    {
        "id": {"type": "string"},
        "issue_iid": {"type": "integer"},
        "body": {"type": "string", "description": "Comment text (supports Markdown)"},
    },
    ["id", "issue_iid", "body"],
)

# =============================================================================
# Pipeline Tools
# =============================================================================

TOOL_LIST_PIPELINES = create_tool(
    "gitlab_list_pipelines",
    "List project pipelines",
    {
        "id": {"type": "string"},
        "status": {"type": "string", "enum": ["running", "pending", "success", "failed", "canceled"]},
        "ref": {"type": "string"},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id"],
)

TOOL_GET_PIPELINE = create_tool(
    "gitlab_get_pipeline",
    "Get pipeline details",
    {"id": {"type": "string"}, "pipeline_id": {"type": "integer"}},
    ["id", "pipeline_id"],
)

TOOL_CREATE_PIPELINE = create_tool(
    "gitlab_create_pipeline",
    "Create a new pipeline",
    {
        "id": {"type": "string"},
        "ref": {"type": "string", "description": "Branch or tag name"},
        "variables": {"type": "array", "items": {"type": "object"}},
    },
    ["id", "ref"],
)

TOOL_RETRY_PIPELINE = create_tool(
    "gitlab_retry_pipeline",
    "Retry a pipeline",
    {"id": {"type": "string"}, "pipeline_id": {"type": "integer"}},
    ["id", "pipeline_id"],
)

TOOL_CANCEL_PIPELINE = create_tool(
    "gitlab_cancel_pipeline",
    "Cancel a pipeline",
    {"id": {"type": "string"}, "pipeline_id": {"type": "integer"}},
    ["id", "pipeline_id"],
)

TOOL_DELETE_PIPELINE = create_tool(
    "gitlab_delete_pipeline",
    "Delete a pipeline",
    {"id": {"type": "string"}, "pipeline_id": {"type": "integer"}},
    ["id", "pipeline_id"],
)

# =============================================================================
# Job Tools
# =============================================================================

TOOL_LIST_JOBS = create_tool(
    "gitlab_list_jobs",
    "List project jobs",
    {
        "id": {"type": "string"},
        "scope": {"type": "array", "items": {"type": "string"}},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id"],
)

TOOL_LIST_PIPELINE_JOBS = create_tool(
    "gitlab_list_pipeline_jobs",
    "List jobs for a pipeline",
    {"id": {"type": "string"}, "pipeline_id": {"type": "integer"}},
    ["id", "pipeline_id"],
)

TOOL_GET_JOB = create_tool(
    "gitlab_get_job",
    "Get job details",
    {"id": {"type": "string"}, "job_id": {"type": "integer"}},
    ["id", "job_id"],
)

TOOL_RETRY_JOB = create_tool(
    "gitlab_retry_job",
    "Retry a job",
    {"id": {"type": "string"}, "job_id": {"type": "integer"}},
    ["id", "job_id"],
)

TOOL_CANCEL_JOB = create_tool(
    "gitlab_cancel_job",
    "Cancel a job",
    {"id": {"type": "string"}, "job_id": {"type": "integer"}},
    ["id", "job_id"],
)

TOOL_GET_JOB_TRACE = create_tool(
    "gitlab_get_job_trace",
    "Get job log/trace",
    {"id": {"type": "string"}, "job_id": {"type": "integer"}},
    ["id", "job_id"],
)

# =============================================================================
# Branch Tools
# =============================================================================

TOOL_LIST_BRANCHES = create_tool(
    "gitlab_list_branches",
    "List repository branches",
    {
        "id": {"type": "string"},
        "search": {"type": "string"},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id"],
)

TOOL_GET_BRANCH = create_tool(
    "gitlab_get_branch",
    "Get branch details",
    {"id": {"type": "string"}, "branch": {"type": "string"}},
    ["id", "branch"],
)

TOOL_CREATE_BRANCH = create_tool(
    "gitlab_create_branch",
    "Create a branch",
    {
        "id": {"type": "string"},
        "branch": {"type": "string", "description": "New branch name"},
        "ref": {"type": "string", "description": "Source branch/commit"},
    },
    ["id", "branch", "ref"],
)

TOOL_DELETE_BRANCH = create_tool(
    "gitlab_delete_branch",
    "Delete a branch",
    {"id": {"type": "string"}, "branch": {"type": "string"}},
    ["id", "branch"],
)

# =============================================================================
# Commit Tools
# =============================================================================

TOOL_LIST_COMMITS = create_tool(
    "gitlab_list_commits",
    "List repository commits",
    {
        "id": {"type": "string"},
        "ref_name": {"type": "string"},
        "since": {"type": "string", "description": "ISO 8601 date"},
        "until": {"type": "string", "description": "ISO 8601 date"},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id"],
)

TOOL_GET_COMMIT = create_tool(
    "gitlab_get_commit",
    "Get commit details",
    {"id": {"type": "string"}, "sha": {"type": "string"}},
    ["id", "sha"],
)

TOOL_GET_COMMIT_DIFF = create_tool(
    "gitlab_get_commit_diff",
    "Get commit diff",
    {"id": {"type": "string"}, "sha": {"type": "string"}},
    ["id", "sha"],
)

TOOL_CREATE_COMMIT = create_tool(
    "gitlab_create_commit",
    "Create a commit with file changes",
    {
        "id": {"type": "string"},
        "branch": {"type": "string"},
        "commit_message": {"type": "string"},
        "actions": {"type": "array", "items": {"type": "object"}, "description": "File actions"},
    },
    ["id", "branch", "commit_message", "actions"],
)

# =============================================================================
# Repository File Tools
# =============================================================================

TOOL_GET_FILE = create_tool(
    "gitlab_get_file",
    "Get file content from repository",
    {
        "id": {"type": "string"},
        "file_path": {"type": "string"},
        "ref": {"type": "string", "default": "main"},
    },
    ["id", "file_path"],
)

TOOL_CREATE_FILE = create_tool(
    "gitlab_create_file",
    "Create a file in repository",
    {
        "id": {"type": "string"},
        "file_path": {"type": "string"},
        "branch": {"type": "string"},
        "content": {"type": "string"},
        "commit_message": {"type": "string"},
    },
    ["id", "file_path", "branch", "content", "commit_message"],
)

TOOL_UPDATE_FILE = create_tool(
    "gitlab_update_file",
    "Update a file in repository",
    {
        "id": {"type": "string"},
        "file_path": {"type": "string"},
        "branch": {"type": "string"},
        "content": {"type": "string"},
        "commit_message": {"type": "string"},
    },
    ["id", "file_path", "branch", "content", "commit_message"],
)

TOOL_DELETE_FILE = create_tool(
    "gitlab_delete_file",
    "Delete a file from repository",
    {
        "id": {"type": "string"},
        "file_path": {"type": "string"},
        "branch": {"type": "string"},
        "commit_message": {"type": "string"},
    },
    ["id", "file_path", "branch", "commit_message"],
)

TOOL_LIST_REPOSITORY_TREE = create_tool(
    "gitlab_list_repository_tree",
    "List repository files and directories",
    {
        "id": {"type": "string"},
        "path": {"type": "string", "default": ""},
        "ref": {"type": "string", "default": "main"},
        "recursive": {"type": "boolean", "default": False},
    },
    ["id"],
)

# =============================================================================
# User Tools
# =============================================================================

TOOL_LIST_USERS = create_tool(
    "gitlab_list_users",
    "List users",
    {
        "search": {"type": "string"},
        "username": {"type": "string"},
        "active": {"type": "boolean"},
        "per_page": {"type": "integer", "default": 20},
    },
)

TOOL_GET_USER = create_tool(
    "gitlab_get_user",
    "Get user details",
    {"user_id": {"type": "integer"}},
    ["user_id"],
)

TOOL_GET_CURRENT_USER = create_tool(
    "gitlab_get_current_user",
    "Get current authenticated user",
    {},
)

# =============================================================================
# CI/CD Variables Tools
# =============================================================================

TOOL_LIST_PROJECT_VARIABLES = create_tool(
    "gitlab_list_project_variables",
    "List project CI/CD variables",
    {"id": {"type": "string"}},
    ["id"],
)

TOOL_GET_PROJECT_VARIABLE = create_tool(
    "gitlab_get_project_variable",
    "Get a project variable",
    {"id": {"type": "string"}, "key": {"type": "string"}},
    ["id", "key"],
)

TOOL_CREATE_PROJECT_VARIABLE = create_tool(
    "gitlab_create_project_variable",
    "Create a project variable",
    {
        "id": {"type": "string"},
        "key": {"type": "string"},
        "value": {"type": "string"},
        "protected": {"type": "boolean"},
        "masked": {"type": "boolean"},
    },
    ["id", "key", "value"],
)

TOOL_DELETE_PROJECT_VARIABLE = create_tool(
    "gitlab_delete_project_variable",
    "Delete a project variable",
    {"id": {"type": "string"}, "key": {"type": "string"}},
    ["id", "key"],
)

# =============================================================================
# Runner Tools
# =============================================================================

TOOL_LIST_RUNNERS = create_tool(
    "gitlab_list_runners",
    "List runners",
    {
        "scope": {"type": "string", "enum": ["active", "paused", "online", "offline"]},
        "type": {"type": "string", "enum": ["instance_type", "group_type", "project_type"]},
        "per_page": {"type": "integer", "default": 20},
    },
)

TOOL_GET_RUNNER = create_tool(
    "gitlab_get_runner",
    "Get runner details",
    {"runner_id": {"type": "integer"}},
    ["runner_id"],
)

TOOL_LIST_PROJECT_RUNNERS = create_tool(
    "gitlab_list_project_runners",
    "List project runners",
    {"id": {"type": "string"}},
    ["id"],
)

# =============================================================================
# Webhook/Hook Tools
# =============================================================================

TOOL_LIST_PROJECT_HOOKS = create_tool(
    "gitlab_list_project_hooks",
    "List project webhooks",
    {"id": {"type": "string"}},
    ["id"],
)

TOOL_CREATE_PROJECT_HOOK = create_tool(
    "gitlab_create_project_hook",
    "Create a project webhook",
    {
        "id": {"type": "string"},
        "url": {"type": "string"},
        "push_events": {"type": "boolean"},
        "merge_requests_events": {"type": "boolean"},
        "issues_events": {"type": "boolean"},
        "pipeline_events": {"type": "boolean"},
    },
    ["id", "url"],
)

TOOL_DELETE_PROJECT_HOOK = create_tool(
    "gitlab_delete_project_hook",
    "Delete a project webhook",
    {"id": {"type": "string"}, "hook_id": {"type": "integer"}},
    ["id", "hook_id"],
)

# =============================================================================
# Label Tools
# =============================================================================

TOOL_LIST_PROJECT_LABELS = create_tool(
    "gitlab_list_project_labels",
    "List project labels",
    {"id": {"type": "string"}},
    ["id"],
)

TOOL_CREATE_PROJECT_LABEL = create_tool(
    "gitlab_create_project_label",
    "Create a project label",
    {
        "id": {"type": "string"},
        "name": {"type": "string"},
        "color": {"type": "string", "description": "Hex color code"},
        "description": {"type": "string"},
    },
    ["id", "name", "color"],
)

# =============================================================================
# Milestone Tools
# =============================================================================

TOOL_LIST_MILESTONES = create_tool(
    "gitlab_list_milestones",
    "List project milestones",
    {
        "id": {"type": "string"},
        "state": {"type": "string", "enum": ["active", "closed"]},
    },
    ["id"],
)

TOOL_CREATE_MILESTONE = create_tool(
    "gitlab_create_milestone",
    "Create a project milestone",
    {
        "id": {"type": "string"},
        "title": {"type": "string"},
        "description": {"type": "string"},
        "due_date": {"type": "string"},
        "start_date": {"type": "string"},
    },
    ["id", "title"],
)

# =============================================================================
# Tag Tools
# =============================================================================

TOOL_LIST_TAGS = create_tool(
    "gitlab_list_tags",
    "List repository tags",
    {"id": {"type": "string"}, "search": {"type": "string"}},
    ["id"],
)

TOOL_CREATE_TAG = create_tool(
    "gitlab_create_tag",
    "Create a tag",
    {
        "id": {"type": "string"},
        "tag_name": {"type": "string"},
        "ref": {"type": "string"},
        "message": {"type": "string"},
    },
    ["id", "tag_name", "ref"],
)

TOOL_DELETE_TAG = create_tool(
    "gitlab_delete_tag",
    "Delete a tag",
    {"id": {"type": "string"}, "tag_name": {"type": "string"}},
    ["id", "tag_name"],
)

# =============================================================================
# Release Tools
# =============================================================================

TOOL_LIST_RELEASES = create_tool(
    "gitlab_list_releases",
    "List project releases",
    {"id": {"type": "string"}},
    ["id"],
)

TOOL_CREATE_RELEASE = create_tool(
    "gitlab_create_release",
    "Create a release",
    {
        "id": {"type": "string"},
        "tag_name": {"type": "string"},
        "name": {"type": "string"},
        "description": {"type": "string"},
    },
    ["id", "tag_name"],
)

TOOL_GET_RELEASE = create_tool(
    "gitlab_get_release",
    "Get release details",
    {"id": {"type": "string"}, "tag_name": {"type": "string"}},
    ["id", "tag_name"],
)

TOOL_UPDATE_RELEASE = create_tool(
    "gitlab_update_release",
    "Update a release",
    {
        "id": {"type": "string"},
        "tag_name": {"type": "string"},
        "name": {"type": "string"},
        "description": {"type": "string"},
    },
    ["id", "tag_name"],
)

TOOL_DELETE_RELEASE = create_tool(
    "gitlab_delete_release",
    "Delete a release",
    {"id": {"type": "string"}, "tag_name": {"type": "string"}},
    ["id", "tag_name"],
)

# =============================================================================
# MR Approvals Tools
# =============================================================================

TOOL_GET_MR_APPROVALS = create_tool(
    "gitlab_get_merge_request_approvals",
    "Get merge request approval status",
    {"id": {"type": "string"}, "mr_iid": {"type": "integer"}},
    ["id", "mr_iid"],
)

TOOL_GET_MR_APPROVAL_RULES = create_tool(
    "gitlab_get_merge_request_approval_rules",
    "Get merge request approval rules",
    {"id": {"type": "string"}, "mr_iid": {"type": "integer"}},
    ["id", "mr_iid"],
)

TOOL_UNAPPROVE_MR = create_tool(
    "gitlab_unapprove_merge_request",
    "Remove approval from a merge request",
    {"id": {"type": "string"}, "mr_iid": {"type": "integer"}},
    ["id", "mr_iid"],
)

TOOL_REBASE_MR = create_tool(
    "gitlab_rebase_merge_request",
    "Rebase a merge request",
    {"id": {"type": "string"}, "mr_iid": {"type": "integer"}},
    ["id", "mr_iid"],
)

# =============================================================================
# MR Discussions Tools
# =============================================================================

TOOL_LIST_MR_DISCUSSIONS = create_tool(
    "gitlab_list_merge_request_discussions",
    "List discussions on a merge request",
    {
        "id": {"type": "string"},
        "mr_iid": {"type": "integer"},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id", "mr_iid"],
)

TOOL_CREATE_MR_DISCUSSION = create_tool(
    "gitlab_create_merge_request_discussion",
    "Create a new discussion on a merge request (threaded comment)",
    {
        "id": {"type": "string"},
        "mr_iid": {"type": "integer"},
        "body": {"type": "string", "description": "Discussion body (Markdown supported)"},
        "position": {"type": "object", "description": "Position for diff discussions"},
    },
    ["id", "mr_iid", "body"],
)

TOOL_RESOLVE_MR_DISCUSSION = create_tool(
    "gitlab_resolve_merge_request_discussion",
    "Resolve or unresolve a discussion",
    {
        "id": {"type": "string"},
        "mr_iid": {"type": "integer"},
        "discussion_id": {"type": "string"},
        "resolved": {"type": "boolean"},
    },
    ["id", "mr_iid", "discussion_id", "resolved"],
)

TOOL_ADD_MR_DISCUSSION_NOTE = create_tool(
    "gitlab_add_merge_request_discussion_note",
    "Add a note to an existing discussion",
    {
        "id": {"type": "string"},
        "mr_iid": {"type": "integer"},
        "discussion_id": {"type": "string"},
        "body": {"type": "string"},
    },
    ["id", "mr_iid", "discussion_id", "body"],
)

# =============================================================================
# Issue Discussions Tools
# =============================================================================

TOOL_LIST_ISSUE_DISCUSSIONS = create_tool(
    "gitlab_list_issue_discussions",
    "List discussions on an issue",
    {
        "id": {"type": "string"},
        "issue_iid": {"type": "integer"},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id", "issue_iid"],
)

TOOL_CREATE_ISSUE_DISCUSSION = create_tool(
    "gitlab_create_issue_discussion",
    "Create a new discussion on an issue",
    {
        "id": {"type": "string"},
        "issue_iid": {"type": "integer"},
        "body": {"type": "string"},
    },
    ["id", "issue_iid", "body"],
)

# =============================================================================
# Protected Branches Tools
# =============================================================================

TOOL_LIST_PROTECTED_BRANCHES = create_tool(
    "gitlab_list_protected_branches",
    "List protected branches",
    {"id": {"type": "string"}},
    ["id"],
)

TOOL_GET_PROTECTED_BRANCH = create_tool(
    "gitlab_get_protected_branch",
    "Get protected branch settings",
    {"id": {"type": "string"}, "name": {"type": "string"}},
    ["id", "name"],
)

TOOL_PROTECT_BRANCH = create_tool(
    "gitlab_protect_branch",
    "Protect a branch",
    {
        "id": {"type": "string"},
        "name": {"type": "string"},
        "push_access_level": {"type": "integer", "description": "0=No access, 30=Developer, 40=Maintainer"},
        "merge_access_level": {"type": "integer"},
        "allow_force_push": {"type": "boolean"},
    },
    ["id", "name"],
)

TOOL_UNPROTECT_BRANCH = create_tool(
    "gitlab_unprotect_branch",
    "Unprotect a branch",
    {"id": {"type": "string"}, "name": {"type": "string"}},
    ["id", "name"],
)

# =============================================================================
# Protected Tags Tools
# =============================================================================

TOOL_LIST_PROTECTED_TAGS = create_tool(
    "gitlab_list_protected_tags",
    "List protected tags",
    {"id": {"type": "string"}},
    ["id"],
)

TOOL_PROTECT_TAG = create_tool(
    "gitlab_protect_tag",
    "Protect a tag",
    {
        "id": {"type": "string"},
        "name": {"type": "string"},
        "create_access_level": {"type": "integer"},
    },
    ["id", "name"],
)

TOOL_UNPROTECT_TAG = create_tool(
    "gitlab_unprotect_tag",
    "Unprotect a tag",
    {"id": {"type": "string"}, "name": {"type": "string"}},
    ["id", "name"],
)

# =============================================================================
# Deploy Keys Tools
# =============================================================================

TOOL_LIST_DEPLOY_KEYS = create_tool(
    "gitlab_list_deploy_keys",
    "List project deploy keys",
    {"id": {"type": "string"}},
    ["id"],
)

TOOL_GET_DEPLOY_KEY = create_tool(
    "gitlab_get_deploy_key",
    "Get deploy key details",
    {"id": {"type": "string"}, "key_id": {"type": "integer"}},
    ["id", "key_id"],
)

TOOL_CREATE_DEPLOY_KEY = create_tool(
    "gitlab_create_deploy_key",
    "Create a deploy key",
    {
        "id": {"type": "string"},
        "title": {"type": "string"},
        "key": {"type": "string", "description": "Public SSH key"},
        "can_push": {"type": "boolean"},
    },
    ["id", "title", "key"],
)

TOOL_DELETE_DEPLOY_KEY = create_tool(
    "gitlab_delete_deploy_key",
    "Delete a deploy key",
    {"id": {"type": "string"}, "key_id": {"type": "integer"}},
    ["id", "key_id"],
)

# =============================================================================
# Deploy Tokens Tools
# =============================================================================

TOOL_LIST_PROJECT_DEPLOY_TOKENS = create_tool(
    "gitlab_list_project_deploy_tokens",
    "List project deploy tokens",
    {"id": {"type": "string"}},
    ["id"],
)

TOOL_CREATE_PROJECT_DEPLOY_TOKEN = create_tool(
    "gitlab_create_project_deploy_token",
    "Create a project deploy token",
    {
        "id": {"type": "string"},
        "name": {"type": "string"},
        "scopes": {"type": "array", "items": {"type": "string"}},
        "expires_at": {"type": "string"},
        "username": {"type": "string"},
    },
    ["id", "name", "scopes"],
)

TOOL_DELETE_PROJECT_DEPLOY_TOKEN = create_tool(
    "gitlab_delete_project_deploy_token",
    "Delete a project deploy token",
    {"id": {"type": "string"}, "token_id": {"type": "integer"}},
    ["id", "token_id"],
)

# =============================================================================
# Environments Tools
# =============================================================================

TOOL_LIST_ENVIRONMENTS = create_tool(
    "gitlab_list_environments",
    "List project environments",
    {
        "id": {"type": "string"},
        "name": {"type": "string"},
        "states": {"type": "string", "enum": ["available", "stopped"]},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id"],
)

TOOL_GET_ENVIRONMENT = create_tool(
    "gitlab_get_environment",
    "Get environment details",
    {"id": {"type": "string"}, "environment_id": {"type": "integer"}},
    ["id", "environment_id"],
)

TOOL_CREATE_ENVIRONMENT = create_tool(
    "gitlab_create_environment",
    "Create an environment",
    {
        "id": {"type": "string"},
        "name": {"type": "string"},
        "external_url": {"type": "string"},
    },
    ["id", "name"],
)

TOOL_UPDATE_ENVIRONMENT = create_tool(
    "gitlab_update_environment",
    "Update an environment",
    {
        "id": {"type": "string"},
        "environment_id": {"type": "integer"},
        "name": {"type": "string"},
        "external_url": {"type": "string"},
    },
    ["id", "environment_id"],
)

TOOL_DELETE_ENVIRONMENT = create_tool(
    "gitlab_delete_environment",
    "Delete an environment",
    {"id": {"type": "string"}, "environment_id": {"type": "integer"}},
    ["id", "environment_id"],
)

TOOL_STOP_ENVIRONMENT = create_tool(
    "gitlab_stop_environment",
    "Stop an environment",
    {"id": {"type": "string"}, "environment_id": {"type": "integer"}},
    ["id", "environment_id"],
)

# =============================================================================
# Deployments Tools
# =============================================================================

TOOL_LIST_DEPLOYMENTS = create_tool(
    "gitlab_list_deployments",
    "List project deployments",
    {
        "id": {"type": "string"},
        "environment": {"type": "string"},
        "status": {"type": "string", "enum": ["created", "running", "success", "failed", "canceled"]},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id"],
)

TOOL_GET_DEPLOYMENT = create_tool(
    "gitlab_get_deployment",
    "Get deployment details",
    {"id": {"type": "string"}, "deployment_id": {"type": "integer"}},
    ["id", "deployment_id"],
)

# =============================================================================
# Project Members Tools
# =============================================================================

TOOL_LIST_PROJECT_MEMBERS = create_tool(
    "gitlab_list_project_members",
    "List project members",
    {
        "id": {"type": "string"},
        "query": {"type": "string"},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id"],
)

TOOL_GET_PROJECT_MEMBER = create_tool(
    "gitlab_get_project_member",
    "Get project member details",
    {"id": {"type": "string"}, "user_id": {"type": "integer"}},
    ["id", "user_id"],
)

TOOL_ADD_PROJECT_MEMBER = create_tool(
    "gitlab_add_project_member",
    "Add a member to a project",
    {
        "id": {"type": "string"},
        "user_id": {"type": "integer"},
        "access_level": {"type": "integer", "description": "10=Guest, 20=Reporter, 30=Developer, 40=Maintainer, 50=Owner"},
        "expires_at": {"type": "string", "description": "Expiration date (YYYY-MM-DD)"},
    },
    ["id", "user_id", "access_level"],
)

TOOL_UPDATE_PROJECT_MEMBER = create_tool(
    "gitlab_update_project_member",
    "Update a project member's access level",
    {
        "id": {"type": "string"},
        "user_id": {"type": "integer"},
        "access_level": {"type": "integer"},
        "expires_at": {"type": "string"},
    },
    ["id", "user_id", "access_level"],
)

TOOL_REMOVE_PROJECT_MEMBER = create_tool(
    "gitlab_remove_project_member",
    "Remove a member from a project",
    {"id": {"type": "string"}, "user_id": {"type": "integer"}},
    ["id", "user_id"],
)

# =============================================================================
# Project Access Tokens Tools
# =============================================================================

TOOL_LIST_PROJECT_ACCESS_TOKENS = create_tool(
    "gitlab_list_project_access_tokens",
    "List project access tokens",
    {"id": {"type": "string"}},
    ["id"],
)

TOOL_CREATE_PROJECT_ACCESS_TOKEN = create_tool(
    "gitlab_create_project_access_token",
    "Create a project access token",
    {
        "id": {"type": "string"},
        "name": {"type": "string"},
        "scopes": {"type": "array", "items": {"type": "string"}},
        "access_level": {"type": "integer"},
        "expires_at": {"type": "string"},
    },
    ["id", "name", "scopes"],
)

TOOL_REVOKE_PROJECT_ACCESS_TOKEN = create_tool(
    "gitlab_revoke_project_access_token",
    "Revoke a project access token",
    {"id": {"type": "string"}, "token_id": {"type": "integer"}},
    ["id", "token_id"],
)

# =============================================================================
# Repository Compare Tools
# =============================================================================

TOOL_COMPARE_REPOSITORY = create_tool(
    "gitlab_compare_repository",
    "Compare branches, tags, or commits",
    {
        "id": {"type": "string"},
        "from_": {"type": "string", "description": "Source branch/tag/commit"},
        "to": {"type": "string", "description": "Target branch/tag/commit"},
        "straight": {"type": "boolean", "description": "Compare directly (true) or merge-base (false)"},
    },
    ["id", "from_", "to"],
)

TOOL_GET_REPOSITORY_CONTRIBUTORS = create_tool(
    "gitlab_get_repository_contributors",
    "Get repository contributors",
    {"id": {"type": "string"}, "per_page": {"type": "integer", "default": 20}},
    ["id"],
)

# =============================================================================
# MR Diffs Tools
# =============================================================================

TOOL_LIST_MR_DIFFS = create_tool(
    "gitlab_list_merge_request_diffs",
    "List merge request diff versions",
    {"id": {"type": "string"}, "mr_iid": {"type": "integer"}},
    ["id", "mr_iid"],
)

TOOL_GET_MR_DIFF = create_tool(
    "gitlab_get_merge_request_diff",
    "Get a specific merge request diff version",
    {
        "id": {"type": "string"},
        "mr_iid": {"type": "integer"},
        "version_id": {"type": "integer"},
    },
    ["id", "mr_iid", "version_id"],
)

# =============================================================================
# Award Emoji Tools
# =============================================================================

TOOL_LIST_MR_AWARD_EMOJIS = create_tool(
    "gitlab_list_merge_request_award_emojis",
    "List award emojis on a merge request",
    {"id": {"type": "string"}, "mr_iid": {"type": "integer"}},
    ["id", "mr_iid"],
)

TOOL_CREATE_MR_AWARD_EMOJI = create_tool(
    "gitlab_create_merge_request_award_emoji",
    "Add an award emoji to a merge request",
    {
        "id": {"type": "string"},
        "mr_iid": {"type": "integer"},
        "name": {"type": "string", "description": "Emoji name without colons (e.g., 'thumbsup')"},
    },
    ["id", "mr_iid", "name"],
)

TOOL_DELETE_MR_AWARD_EMOJI = create_tool(
    "gitlab_delete_merge_request_award_emoji",
    "Remove an award emoji from a merge request",
    {
        "id": {"type": "string"},
        "mr_iid": {"type": "integer"},
        "award_id": {"type": "integer"},
    },
    ["id", "mr_iid", "award_id"],
)

TOOL_LIST_ISSUE_AWARD_EMOJIS = create_tool(
    "gitlab_list_issue_award_emojis",
    "List award emojis on an issue",
    {"id": {"type": "string"}, "issue_iid": {"type": "integer"}},
    ["id", "issue_iid"],
)

TOOL_CREATE_ISSUE_AWARD_EMOJI = create_tool(
    "gitlab_create_issue_award_emoji",
    "Add an award emoji to an issue",
    {
        "id": {"type": "string"},
        "issue_iid": {"type": "integer"},
        "name": {"type": "string"},
    },
    ["id", "issue_iid", "name"],
)

# =============================================================================
# Time Tracking Tools
# =============================================================================

TOOL_GET_ISSUE_TIME_STATS = create_tool(
    "gitlab_get_issue_time_stats",
    "Get time tracking stats for an issue",
    {"id": {"type": "string"}, "issue_iid": {"type": "integer"}},
    ["id", "issue_iid"],
)

TOOL_SET_ISSUE_TIME_ESTIMATE = create_tool(
    "gitlab_set_issue_time_estimate",
    "Set time estimate for an issue",
    {
        "id": {"type": "string"},
        "issue_iid": {"type": "integer"},
        "duration": {"type": "string", "description": "Duration (e.g., '3h', '2d', '1w')"},
    },
    ["id", "issue_iid", "duration"],
)

TOOL_ADD_ISSUE_TIME_SPENT = create_tool(
    "gitlab_add_issue_time_spent",
    "Add time spent on an issue",
    {
        "id": {"type": "string"},
        "issue_iid": {"type": "integer"},
        "duration": {"type": "string"},
        "summary": {"type": "string"},
    },
    ["id", "issue_iid", "duration"],
)

TOOL_RESET_ISSUE_TIME_SPENT = create_tool(
    "gitlab_reset_issue_time_spent",
    "Reset time spent on an issue",
    {"id": {"type": "string"}, "issue_iid": {"type": "integer"}},
    ["id", "issue_iid"],
)

TOOL_GET_MR_TIME_STATS = create_tool(
    "gitlab_get_merge_request_time_stats",
    "Get time tracking stats for a merge request",
    {"id": {"type": "string"}, "mr_iid": {"type": "integer"}},
    ["id", "mr_iid"],
)

TOOL_ADD_MR_TIME_SPENT = create_tool(
    "gitlab_add_merge_request_time_spent",
    "Add time spent on a merge request",
    {
        "id": {"type": "string"},
        "mr_iid": {"type": "integer"},
        "duration": {"type": "string"},
    },
    ["id", "mr_iid", "duration"],
)

# =============================================================================
# Todos Tools
# =============================================================================

TOOL_LIST_TODOS = create_tool(
    "gitlab_list_todos",
    "List current user's todos",
    {
        "action": {"type": "string", "enum": ["assigned", "mentioned", "build_failed", "marked", "approval_required", "unmergeable", "directly_addressed"]},
        "state": {"type": "string", "enum": ["pending", "done"]},
        "type": {"type": "string", "enum": ["Issue", "MergeRequest", "Epic"]},
        "per_page": {"type": "integer", "default": 20},
    },
)

TOOL_MARK_TODO_DONE = create_tool(
    "gitlab_mark_todo_done",
    "Mark a todo as done",
    {"todo_id": {"type": "integer"}},
    ["todo_id"],
)

TOOL_MARK_ALL_TODOS_DONE = create_tool(
    "gitlab_mark_all_todos_done",
    "Mark all todos as done",
    {},
)

TOOL_CREATE_ISSUE_TODO = create_tool(
    "gitlab_create_issue_todo",
    "Create a todo for an issue",
    {"id": {"type": "string"}, "issue_iid": {"type": "integer"}},
    ["id", "issue_iid"],
)

TOOL_CREATE_MR_TODO = create_tool(
    "gitlab_create_merge_request_todo",
    "Create a todo for a merge request",
    {"id": {"type": "string"}, "mr_iid": {"type": "integer"}},
    ["id", "mr_iid"],
)

# =============================================================================
# Search Tools
# =============================================================================

TOOL_SEARCH_GLOBAL = create_tool(
    "gitlab_search_global",
    "Search across GitLab",
    {
        "scope": {"type": "string", "enum": ["projects", "issues", "merge_requests", "milestones", "users", "commits", "blobs"]},
        "search": {"type": "string"},
        "per_page": {"type": "integer", "default": 20},
    },
    ["scope", "search"],
)

TOOL_SEARCH_PROJECT = create_tool(
    "gitlab_search_project",
    "Search within a project",
    {
        "id": {"type": "string"},
        "scope": {"type": "string", "enum": ["issues", "merge_requests", "milestones", "notes", "wiki_blobs", "commits", "blobs", "users"]},
        "search": {"type": "string"},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id", "scope", "search"],
)

TOOL_SEARCH_GROUP = create_tool(
    "gitlab_search_group",
    "Search within a group",
    {
        "id": {"type": "string"},
        "scope": {"type": "string", "enum": ["projects", "issues", "merge_requests", "milestones", "users", "commits", "blobs"]},
        "search": {"type": "string"},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id", "scope", "search"],
)

# =============================================================================
# Namespace Tools
# =============================================================================

TOOL_LIST_NAMESPACES = create_tool(
    "gitlab_list_namespaces",
    "List namespaces",
    {"search": {"type": "string"}, "per_page": {"type": "integer", "default": 20}},
)

TOOL_GET_NAMESPACE = create_tool(
    "gitlab_get_namespace",
    "Get namespace details",
    {"namespace_id": {"type": "integer"}},
    ["namespace_id"],
)

# =============================================================================
# Events Tools
# =============================================================================

TOOL_LIST_PROJECT_EVENTS = create_tool(
    "gitlab_list_project_events",
    "List project events/activity",
    {
        "id": {"type": "string"},
        "action": {"type": "string", "enum": ["created", "updated", "closed", "reopened", "pushed", "commented", "merged", "joined", "left", "destroyed", "expired"]},
        "target_type": {"type": "string", "enum": ["issue", "milestone", "merge_request", "note", "project", "snippet", "user"]},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id"],
)

TOOL_LIST_USER_EVENTS = create_tool(
    "gitlab_list_user_events",
    "List user events/activity",
    {
        "user_id": {"type": "integer"},
        "action": {"type": "string"},
        "per_page": {"type": "integer", "default": 20},
    },
    ["user_id"],
)

# =============================================================================
# Snippets Tools
# =============================================================================

TOOL_LIST_PROJECT_SNIPPETS = create_tool(
    "gitlab_list_project_snippets",
    "List project snippets",
    {"id": {"type": "string"}, "per_page": {"type": "integer", "default": 20}},
    ["id"],
)

TOOL_GET_PROJECT_SNIPPET = create_tool(
    "gitlab_get_project_snippet",
    "Get project snippet details",
    {"id": {"type": "string"}, "snippet_id": {"type": "integer"}},
    ["id", "snippet_id"],
)

TOOL_CREATE_PROJECT_SNIPPET = create_tool(
    "gitlab_create_project_snippet",
    "Create a project snippet",
    {
        "id": {"type": "string"},
        "title": {"type": "string"},
        "file_name": {"type": "string"},
        "content": {"type": "string"},
        "visibility": {"type": "string", "enum": ["private", "internal", "public"]},
        "description": {"type": "string"},
    },
    ["id", "title", "file_name", "content"],
)

TOOL_UPDATE_PROJECT_SNIPPET = create_tool(
    "gitlab_update_project_snippet",
    "Update a project snippet",
    {
        "id": {"type": "string"},
        "snippet_id": {"type": "integer"},
        "title": {"type": "string"},
        "file_name": {"type": "string"},
        "content": {"type": "string"},
        "visibility": {"type": "string"},
    },
    ["id", "snippet_id"],
)

TOOL_DELETE_PROJECT_SNIPPET = create_tool(
    "gitlab_delete_project_snippet",
    "Delete a project snippet",
    {"id": {"type": "string"}, "snippet_id": {"type": "integer"}},
    ["id", "snippet_id"],
)

TOOL_GET_SNIPPET_CONTENT = create_tool(
    "gitlab_get_snippet_content",
    "Get raw content of a project snippet",
    {"id": {"type": "string"}, "snippet_id": {"type": "integer"}},
    ["id", "snippet_id"],
)

# =============================================================================
# Wiki Tools
# =============================================================================

TOOL_LIST_WIKI_PAGES = create_tool(
    "gitlab_list_wiki_pages",
    "List project wiki pages",
    {"id": {"type": "string"}, "with_content": {"type": "boolean"}},
    ["id"],
)

TOOL_GET_WIKI_PAGE = create_tool(
    "gitlab_get_wiki_page",
    "Get wiki page content",
    {"id": {"type": "string"}, "slug": {"type": "string"}},
    ["id", "slug"],
)

TOOL_CREATE_WIKI_PAGE = create_tool(
    "gitlab_create_wiki_page",
    "Create a wiki page",
    {
        "id": {"type": "string"},
        "title": {"type": "string"},
        "content": {"type": "string"},
        "format": {"type": "string", "enum": ["markdown", "rdoc", "asciidoc", "org"]},
    },
    ["id", "title", "content"],
)

TOOL_UPDATE_WIKI_PAGE = create_tool(
    "gitlab_update_wiki_page",
    "Update a wiki page",
    {
        "id": {"type": "string"},
        "slug": {"type": "string"},
        "title": {"type": "string"},
        "content": {"type": "string"},
        "format": {"type": "string"},
    },
    ["id", "slug"],
)

TOOL_DELETE_WIKI_PAGE = create_tool(
    "gitlab_delete_wiki_page",
    "Delete a wiki page",
    {"id": {"type": "string"}, "slug": {"type": "string"}},
    ["id", "slug"],
)

# =============================================================================
# Container Registry Tools
# =============================================================================

TOOL_LIST_REGISTRY_REPOSITORIES = create_tool(
    "gitlab_list_registry_repositories",
    "List project container registry repositories",
    {"id": {"type": "string"}, "per_page": {"type": "integer", "default": 20}},
    ["id"],
)

TOOL_DELETE_REGISTRY_REPOSITORY = create_tool(
    "gitlab_delete_registry_repository",
    "Delete a container registry repository",
    {"id": {"type": "string"}, "repository_id": {"type": "integer"}},
    ["id", "repository_id"],
)

TOOL_LIST_REGISTRY_TAGS = create_tool(
    "gitlab_list_registry_tags",
    "List tags in a container registry repository",
    {"id": {"type": "string"}, "repository_id": {"type": "integer"}},
    ["id", "repository_id"],
)

TOOL_GET_REGISTRY_TAG = create_tool(
    "gitlab_get_registry_tag",
    "Get container registry tag details",
    {
        "id": {"type": "string"},
        "repository_id": {"type": "integer"},
        "tag_name": {"type": "string"},
    },
    ["id", "repository_id", "tag_name"],
)

TOOL_DELETE_REGISTRY_TAG = create_tool(
    "gitlab_delete_registry_tag",
    "Delete a container registry tag",
    {
        "id": {"type": "string"},
        "repository_id": {"type": "integer"},
        "tag_name": {"type": "string"},
    },
    ["id", "repository_id", "tag_name"],
)

TOOL_DELETE_REGISTRY_TAGS_BULK = create_tool(
    "gitlab_delete_registry_tags_bulk",
    "Delete multiple container registry tags",
    {
        "id": {"type": "string"},
        "repository_id": {"type": "integer"},
        "name_regex_delete": {"type": "string", "description": "Regex to match tags to delete"},
        "name_regex_keep": {"type": "string", "description": "Regex to match tags to keep"},
        "keep_n": {"type": "integer", "description": "Number of latest tags to keep"},
        "older_than": {"type": "string", "description": "Delete tags older than this (e.g., '1d', '1w')"},
    },
    ["id", "repository_id"],
)

# =============================================================================
# Packages Tools
# =============================================================================

TOOL_LIST_PACKAGES = create_tool(
    "gitlab_list_packages",
    "List project packages",
    {
        "id": {"type": "string"},
        "package_type": {"type": "string", "enum": ["npm", "maven", "conan", "pypi", "nuget", "composer", "generic", "golang", "helm", "terraform_module"]},
        "package_name": {"type": "string"},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id"],
)

TOOL_GET_PACKAGE = create_tool(
    "gitlab_get_package",
    "Get package details",
    {"id": {"type": "string"}, "package_id": {"type": "integer"}},
    ["id", "package_id"],
)

TOOL_DELETE_PACKAGE = create_tool(
    "gitlab_delete_package",
    "Delete a package",
    {"id": {"type": "string"}, "package_id": {"type": "integer"}},
    ["id", "package_id"],
)

TOOL_LIST_PACKAGE_FILES = create_tool(
    "gitlab_list_package_files",
    "List files in a package",
    {"id": {"type": "string"}, "package_id": {"type": "integer"}},
    ["id", "package_id"],
)

# =============================================================================
# Pipeline Schedules Tools
# =============================================================================

TOOL_LIST_PIPELINE_SCHEDULES = create_tool(
    "gitlab_list_pipeline_schedules",
    "List project pipeline schedules",
    {"id": {"type": "string"}},
    ["id"],
)

TOOL_GET_PIPELINE_SCHEDULE = create_tool(
    "gitlab_get_pipeline_schedule",
    "Get pipeline schedule details",
    {"id": {"type": "string"}, "schedule_id": {"type": "integer"}},
    ["id", "schedule_id"],
)

TOOL_CREATE_PIPELINE_SCHEDULE = create_tool(
    "gitlab_create_pipeline_schedule",
    "Create a pipeline schedule",
    {
        "id": {"type": "string"},
        "description": {"type": "string"},
        "ref": {"type": "string"},
        "cron": {"type": "string", "description": "Cron expression (e.g., '0 1 * * *')"},
        "cron_timezone": {"type": "string"},
        "active": {"type": "boolean"},
    },
    ["id", "description", "ref", "cron"],
)

TOOL_UPDATE_PIPELINE_SCHEDULE = create_tool(
    "gitlab_update_pipeline_schedule",
    "Update a pipeline schedule",
    {
        "id": {"type": "string"},
        "schedule_id": {"type": "integer"},
        "description": {"type": "string"},
        "ref": {"type": "string"},
        "cron": {"type": "string"},
        "active": {"type": "boolean"},
    },
    ["id", "schedule_id"],
)

TOOL_DELETE_PIPELINE_SCHEDULE = create_tool(
    "gitlab_delete_pipeline_schedule",
    "Delete a pipeline schedule",
    {"id": {"type": "string"}, "schedule_id": {"type": "integer"}},
    ["id", "schedule_id"],
)

TOOL_RUN_PIPELINE_SCHEDULE = create_tool(
    "gitlab_run_pipeline_schedule",
    "Trigger a pipeline schedule immediately",
    {"id": {"type": "string"}, "schedule_id": {"type": "integer"}},
    ["id", "schedule_id"],
)

TOOL_LIST_SCHEDULE_VARIABLES = create_tool(
    "gitlab_list_pipeline_schedule_variables",
    "List pipeline schedule variables",
    {"id": {"type": "string"}, "schedule_id": {"type": "integer"}},
    ["id", "schedule_id"],
)

TOOL_CREATE_SCHEDULE_VARIABLE = create_tool(
    "gitlab_create_pipeline_schedule_variable",
    "Create a pipeline schedule variable",
    {
        "id": {"type": "string"},
        "schedule_id": {"type": "integer"},
        "key": {"type": "string"},
        "value": {"type": "string"},
    },
    ["id", "schedule_id", "key", "value"],
)

# =============================================================================
# Pipeline Triggers Tools
# =============================================================================

TOOL_LIST_TRIGGERS = create_tool(
    "gitlab_list_triggers",
    "List project pipeline triggers",
    {"id": {"type": "string"}},
    ["id"],
)

TOOL_GET_TRIGGER = create_tool(
    "gitlab_get_trigger",
    "Get pipeline trigger details",
    {"id": {"type": "string"}, "trigger_id": {"type": "integer"}},
    ["id", "trigger_id"],
)

TOOL_CREATE_TRIGGER = create_tool(
    "gitlab_create_trigger",
    "Create a pipeline trigger",
    {"id": {"type": "string"}, "description": {"type": "string"}},
    ["id", "description"],
)

TOOL_UPDATE_TRIGGER = create_tool(
    "gitlab_update_trigger",
    "Update a pipeline trigger",
    {
        "id": {"type": "string"},
        "trigger_id": {"type": "integer"},
        "description": {"type": "string"},
    },
    ["id", "trigger_id", "description"],
)

TOOL_DELETE_TRIGGER = create_tool(
    "gitlab_delete_trigger",
    "Delete a pipeline trigger",
    {"id": {"type": "string"}, "trigger_id": {"type": "integer"}},
    ["id", "trigger_id"],
)

TOOL_RUN_TRIGGER = create_tool(
    "gitlab_run_trigger",
    "Trigger a pipeline using a token",
    {
        "id": {"type": "string"},
        "ref": {"type": "string"},
        "token": {"type": "string"},
        "variables": {"type": "object"},
    },
    ["id", "ref", "token"],
)

# =============================================================================
# Commit Operations Tools
# =============================================================================

TOOL_CHERRY_PICK_COMMIT = create_tool(
    "gitlab_cherry_pick_commit",
    "Cherry-pick a commit to a branch",
    {
        "id": {"type": "string"},
        "sha": {"type": "string"},
        "branch": {"type": "string"},
    },
    ["id", "sha", "branch"],
)

TOOL_REVERT_COMMIT = create_tool(
    "gitlab_revert_commit",
    "Revert a commit to a branch",
    {
        "id": {"type": "string"},
        "sha": {"type": "string"},
        "branch": {"type": "string"},
    },
    ["id", "sha", "branch"],
)

TOOL_LIST_COMMIT_STATUSES = create_tool(
    "gitlab_list_commit_statuses",
    "List commit statuses",
    {
        "id": {"type": "string"},
        "sha": {"type": "string"},
        "ref": {"type": "string"},
        "stage": {"type": "string"},
        "name": {"type": "string"},
    },
    ["id", "sha"],
)

TOOL_CREATE_COMMIT_STATUS = create_tool(
    "gitlab_create_commit_status",
    "Create a commit status",
    {
        "id": {"type": "string"},
        "sha": {"type": "string"},
        "state": {"type": "string", "enum": ["pending", "running", "success", "failed", "canceled"]},
        "ref": {"type": "string"},
        "name": {"type": "string"},
        "target_url": {"type": "string"},
        "description": {"type": "string"},
    },
    ["id", "sha", "state"],
)

TOOL_GET_COMMIT_REFS = create_tool(
    "gitlab_get_commit_refs",
    "Get references (branches/tags) containing a commit",
    {
        "id": {"type": "string"},
        "sha": {"type": "string"},
        "type": {"type": "string", "enum": ["branch", "tag", "all"]},
    },
    ["id", "sha"],
)

TOOL_GET_COMMIT_COMMENTS = create_tool(
    "gitlab_get_commit_comments",
    "Get commit comments",
    {"id": {"type": "string"}, "sha": {"type": "string"}},
    ["id", "sha"],
)

TOOL_CREATE_COMMIT_COMMENT = create_tool(
    "gitlab_create_commit_comment",
    "Add a comment to a commit",
    {
        "id": {"type": "string"},
        "sha": {"type": "string"},
        "note": {"type": "string"},
        "path": {"type": "string"},
        "line": {"type": "integer"},
        "line_type": {"type": "string", "enum": ["new", "old"]},
    },
    ["id", "sha", "note"],
)

# =============================================================================
# Group Variables Tools
# =============================================================================

TOOL_LIST_GROUP_VARIABLES = create_tool(
    "gitlab_list_group_variables",
    "List group CI/CD variables",
    {"id": {"type": "string"}},
    ["id"],
)

TOOL_GET_GROUP_VARIABLE = create_tool(
    "gitlab_get_group_variable",
    "Get a group variable",
    {"id": {"type": "string"}, "key": {"type": "string"}},
    ["id", "key"],
)

TOOL_CREATE_GROUP_VARIABLE = create_tool(
    "gitlab_create_group_variable",
    "Create a group variable",
    {
        "id": {"type": "string"},
        "key": {"type": "string"},
        "value": {"type": "string"},
        "protected": {"type": "boolean"},
        "masked": {"type": "boolean"},
        "environment_scope": {"type": "string"},
    },
    ["id", "key", "value"],
)

TOOL_UPDATE_GROUP_VARIABLE = create_tool(
    "gitlab_update_group_variable",
    "Update a group variable",
    {
        "id": {"type": "string"},
        "key": {"type": "string"},
        "value": {"type": "string"},
        "protected": {"type": "boolean"},
        "masked": {"type": "boolean"},
    },
    ["id", "key"],
)

TOOL_DELETE_GROUP_VARIABLE = create_tool(
    "gitlab_delete_group_variable",
    "Delete a group variable",
    {"id": {"type": "string"}, "key": {"type": "string"}},
    ["id", "key"],
)

# =============================================================================
# Badges Tools
# =============================================================================

TOOL_LIST_PROJECT_BADGES = create_tool(
    "gitlab_list_project_badges",
    "List project badges",
    {"id": {"type": "string"}},
    ["id"],
)

TOOL_CREATE_PROJECT_BADGE = create_tool(
    "gitlab_create_project_badge",
    "Create a project badge",
    {
        "id": {"type": "string"},
        "link_url": {"type": "string"},
        "image_url": {"type": "string"},
        "name": {"type": "string"},
    },
    ["id", "link_url", "image_url"],
)

TOOL_DELETE_PROJECT_BADGE = create_tool(
    "gitlab_delete_project_badge",
    "Delete a project badge",
    {"id": {"type": "string"}, "badge_id": {"type": "integer"}},
    ["id", "badge_id"],
)

# =============================================================================
# Issue Links Tools
# =============================================================================

TOOL_LIST_ISSUE_LINKS = create_tool(
    "gitlab_list_issue_links",
    "List related issues (links)",
    {"id": {"type": "string"}, "issue_iid": {"type": "integer"}},
    ["id", "issue_iid"],
)

TOOL_CREATE_ISSUE_LINK = create_tool(
    "gitlab_create_issue_link",
    "Create a link between two issues",
    {
        "id": {"type": "string"},
        "issue_iid": {"type": "integer"},
        "target_project_id": {"type": "string"},
        "target_issue_iid": {"type": "integer"},
        "link_type": {"type": "string", "enum": ["relates_to", "blocks", "is_blocked_by"]},
    },
    ["id", "issue_iid", "target_project_id", "target_issue_iid"],
)

TOOL_DELETE_ISSUE_LINK = create_tool(
    "gitlab_delete_issue_link",
    "Delete an issue link",
    {
        "id": {"type": "string"},
        "issue_iid": {"type": "integer"},
        "issue_link_id": {"type": "integer"},
    },
    ["id", "issue_iid", "issue_link_id"],
)

# =============================================================================
# MR Related Issues Tools
# =============================================================================

TOOL_LIST_MR_RELATED_ISSUES = create_tool(
    "gitlab_list_merge_request_related_issues",
    "List issues that will be closed when MR is merged",
    {"id": {"type": "string"}, "mr_iid": {"type": "integer"}},
    ["id", "mr_iid"],
)

# =============================================================================
# Project Imports/Exports Tools
# =============================================================================

TOOL_EXPORT_PROJECT = create_tool(
    "gitlab_export_project",
    "Start project export",
    {"id": {"type": "string"}},
    ["id"],
)

TOOL_GET_EXPORT_STATUS = create_tool(
    "gitlab_get_export_status",
    "Get project export status",
    {"id": {"type": "string"}},
    ["id"],
)

TOOL_GET_IMPORT_STATUS = create_tool(
    "gitlab_get_import_status",
    "Get project import status",
    {"id": {"type": "string"}},
    ["id"],
)

# =============================================================================
# System Hooks Tools (Admin only)
# =============================================================================

TOOL_LIST_SYSTEM_HOOKS = create_tool(
    "gitlab_list_system_hooks",
    "List system hooks (admin only)",
    {},
)

TOOL_CREATE_SYSTEM_HOOK = create_tool(
    "gitlab_create_system_hook",
    "Create a system hook (admin only)",
    {
        "url": {"type": "string"},
        "token": {"type": "string"},
        "push_events": {"type": "boolean"},
        "tag_push_events": {"type": "boolean"},
        "merge_requests_events": {"type": "boolean"},
        "repository_update_events": {"type": "boolean"},
    },
    ["url"],
)

TOOL_DELETE_SYSTEM_HOOK = create_tool(
    "gitlab_delete_system_hook",
    "Delete a system hook (admin only)",
    {"hook_id": {"type": "integer"}},
    ["hook_id"],
)

# =============================================================================
# Epics Tools (GitLab Premium/Ultimate)
# =============================================================================

TOOL_LIST_GROUP_EPICS = create_tool(
    "gitlab_list_group_epics",
    "List epics in a group (Premium)",
    {
        "id": {"type": "string", "description": "Group ID or path"},
        "state": {"type": "string", "enum": ["opened", "closed", "all"]},
        "labels": {"type": "array", "items": {"type": "string"}},
        "author_id": {"type": "integer"},
        "search": {"type": "string"},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id"],
)

TOOL_GET_EPIC = create_tool(
    "gitlab_get_epic",
    "Get epic details (Premium)",
    {"id": {"type": "string"}, "epic_iid": {"type": "integer"}},
    ["id", "epic_iid"],
)

TOOL_CREATE_EPIC = create_tool(
    "gitlab_create_epic",
    "Create an epic (Premium)",
    {
        "id": {"type": "string"},
        "title": {"type": "string"},
        "description": {"type": "string"},
        "labels": {"type": "array", "items": {"type": "string"}},
        "start_date": {"type": "string"},
        "end_date": {"type": "string"},
        "confidential": {"type": "boolean"},
    },
    ["id", "title"],
)

TOOL_UPDATE_EPIC = create_tool(
    "gitlab_update_epic",
    "Update an epic (Premium)",
    {
        "id": {"type": "string"},
        "epic_iid": {"type": "integer"},
        "title": {"type": "string"},
        "description": {"type": "string"},
        "labels": {"type": "array", "items": {"type": "string"}},
        "state_event": {"type": "string", "enum": ["close", "reopen"]},
    },
    ["id", "epic_iid"],
)

TOOL_DELETE_EPIC = create_tool(
    "gitlab_delete_epic",
    "Delete an epic (Premium)",
    {"id": {"type": "string"}, "epic_iid": {"type": "integer"}},
    ["id", "epic_iid"],
)

TOOL_LIST_EPIC_ISSUES = create_tool(
    "gitlab_list_epic_issues",
    "List issues assigned to an epic (Premium)",
    {"id": {"type": "string"}, "epic_iid": {"type": "integer"}},
    ["id", "epic_iid"],
)

TOOL_ADD_EPIC_ISSUE = create_tool(
    "gitlab_add_epic_issue",
    "Add an issue to an epic (Premium)",
    {
        "id": {"type": "string"},
        "epic_iid": {"type": "integer"},
        "issue_id": {"type": "integer", "description": "Global issue ID"},
    },
    ["id", "epic_iid", "issue_id"],
)

TOOL_REMOVE_EPIC_ISSUE = create_tool(
    "gitlab_remove_epic_issue",
    "Remove an issue from an epic (Premium)",
    {
        "id": {"type": "string"},
        "epic_iid": {"type": "integer"},
        "epic_issue_id": {"type": "integer"},
    },
    ["id", "epic_iid", "epic_issue_id"],
)

TOOL_LIST_EPIC_NOTES = create_tool(
    "gitlab_list_epic_notes",
    "List notes/comments on an epic (Premium)",
    {"id": {"type": "string"}, "epic_iid": {"type": "integer"}},
    ["id", "epic_iid"],
)

TOOL_CREATE_EPIC_NOTE = create_tool(
    "gitlab_create_epic_note",
    "Add a note to an epic (Premium)",
    {
        "id": {"type": "string"},
        "epic_iid": {"type": "integer"},
        "body": {"type": "string"},
    },
    ["id", "epic_iid", "body"],
)

TOOL_LIST_EPIC_DISCUSSIONS = create_tool(
    "gitlab_list_epic_discussions",
    "List discussions on an epic (Premium)",
    {"id": {"type": "string"}, "epic_iid": {"type": "integer"}},
    ["id", "epic_iid"],
)

TOOL_CREATE_EPIC_DISCUSSION = create_tool(
    "gitlab_create_epic_discussion",
    "Create a discussion on an epic (Premium)",
    {
        "id": {"type": "string"},
        "epic_iid": {"type": "integer"},
        "body": {"type": "string"},
    },
    ["id", "epic_iid", "body"],
)

TOOL_LIST_RELATED_EPICS = create_tool(
    "gitlab_list_related_epics",
    "List related epics (Premium)",
    {"id": {"type": "string"}, "epic_iid": {"type": "integer"}},
    ["id", "epic_iid"],
)

# =============================================================================
# MR Pipelines Tools
# =============================================================================

TOOL_LIST_MR_PIPELINES = create_tool(
    "gitlab_list_merge_request_pipelines",
    "List pipelines for a merge request",
    {
        "id": {"type": "string"},
        "mr_iid": {"type": "integer"},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id", "mr_iid"],
)

TOOL_CREATE_MR_PIPELINE = create_tool(
    "gitlab_create_merge_request_pipeline",
    "Create a new pipeline for a merge request",
    {"id": {"type": "string"}, "mr_iid": {"type": "integer"}},
    ["id", "mr_iid"],
)

# =============================================================================
# MR Reviewers Tools
# =============================================================================

TOOL_LIST_MR_REVIEWERS = create_tool(
    "gitlab_list_merge_request_reviewers",
    "List reviewers for a merge request",
    {"id": {"type": "string"}, "mr_iid": {"type": "integer"}},
    ["id", "mr_iid"],
)

TOOL_ADD_MR_REVIEWER = create_tool(
    "gitlab_add_merge_request_reviewer",
    "Add a reviewer to a merge request",
    {
        "id": {"type": "string"},
        "mr_iid": {"type": "integer"},
        "reviewer_ids": {"type": "array", "items": {"type": "integer"}},
    },
    ["id", "mr_iid", "reviewer_ids"],
)

# =============================================================================
# Project/Group Boards Tools
# =============================================================================

TOOL_LIST_PROJECT_BOARDS = create_tool(
    "gitlab_list_project_boards",
    "List project issue boards",
    {"id": {"type": "string"}},
    ["id"],
)

TOOL_GET_PROJECT_BOARD = create_tool(
    "gitlab_get_project_board",
    "Get project board details",
    {"id": {"type": "string"}, "board_id": {"type": "integer"}},
    ["id", "board_id"],
)

TOOL_CREATE_PROJECT_BOARD = create_tool(
    "gitlab_create_project_board",
    "Create a project board",
    {"id": {"type": "string"}, "name": {"type": "string"}},
    ["id", "name"],
)

TOOL_DELETE_PROJECT_BOARD = create_tool(
    "gitlab_delete_project_board",
    "Delete a project board",
    {"id": {"type": "string"}, "board_id": {"type": "integer"}},
    ["id", "board_id"],
)

TOOL_LIST_BOARD_LISTS = create_tool(
    "gitlab_list_board_lists",
    "List board lists (columns)",
    {"id": {"type": "string"}, "board_id": {"type": "integer"}},
    ["id", "board_id"],
)

TOOL_CREATE_BOARD_LIST = create_tool(
    "gitlab_create_board_list",
    "Create a board list (column)",
    {
        "id": {"type": "string"},
        "board_id": {"type": "integer"},
        "label_id": {"type": "integer"},
    },
    ["id", "board_id", "label_id"],
)

TOOL_DELETE_BOARD_LIST = create_tool(
    "gitlab_delete_board_list",
    "Delete a board list (column)",
    {
        "id": {"type": "string"},
        "board_id": {"type": "integer"},
        "list_id": {"type": "integer"},
    },
    ["id", "board_id", "list_id"],
)

TOOL_LIST_GROUP_BOARDS = create_tool(
    "gitlab_list_group_boards",
    "List group issue boards",
    {"id": {"type": "string"}},
    ["id"],
)

TOOL_GET_GROUP_BOARD = create_tool(
    "gitlab_get_group_board",
    "Get group board details",
    {"id": {"type": "string"}, "board_id": {"type": "integer"}},
    ["id", "board_id"],
)

# =============================================================================
# Project Forks Tools
# =============================================================================

TOOL_LIST_PROJECT_FORKS = create_tool(
    "gitlab_list_project_forks",
    "List forks of a project",
    {
        "id": {"type": "string"},
        "archived": {"type": "boolean"},
        "visibility": {"type": "string", "enum": ["public", "internal", "private"]},
        "order_by": {"type": "string", "enum": ["id", "name", "path", "created_at", "updated_at", "last_activity_at"]},
        "sort": {"type": "string", "enum": ["asc", "desc"]},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id"],
)

# =============================================================================
# File Blame Tools
# =============================================================================

TOOL_GET_FILE_BLAME = create_tool(
    "gitlab_get_file_blame",
    "Get git blame for a file",
    {
        "id": {"type": "string"},
        "file_path": {"type": "string"},
        "ref": {"type": "string", "default": "main"},
    },
    ["id", "file_path"],
)

# =============================================================================
# Repository Archive Tools
# =============================================================================

TOOL_GET_REPOSITORY_ARCHIVE = create_tool(
    "gitlab_get_repository_archive",
    "Download repository archive (returns download URL or base64)",
    {
        "id": {"type": "string"},
        "sha": {"type": "string", "description": "Commit SHA or branch/tag name"},
        "format": {"type": "string", "enum": ["tar.gz", "tar.bz2", "tbz", "tbz2", "tb2", "bz2", "tar", "zip"], "default": "tar.gz"},
    },
    ["id"],
)

# =============================================================================
# Resource Events Tools
# =============================================================================

TOOL_LIST_ISSUE_LABEL_EVENTS = create_tool(
    "gitlab_list_issue_label_events",
    "List label events for an issue",
    {"id": {"type": "string"}, "issue_iid": {"type": "integer"}},
    ["id", "issue_iid"],
)

TOOL_LIST_MR_LABEL_EVENTS = create_tool(
    "gitlab_list_merge_request_label_events",
    "List label events for a merge request",
    {"id": {"type": "string"}, "mr_iid": {"type": "integer"}},
    ["id", "mr_iid"],
)

TOOL_LIST_ISSUE_STATE_EVENTS = create_tool(
    "gitlab_list_issue_state_events",
    "List state events for an issue",
    {"id": {"type": "string"}, "issue_iid": {"type": "integer"}},
    ["id", "issue_iid"],
)

TOOL_LIST_MR_STATE_EVENTS = create_tool(
    "gitlab_list_merge_request_state_events",
    "List state events for a merge request",
    {"id": {"type": "string"}, "mr_iid": {"type": "integer"}},
    ["id", "mr_iid"],
)

TOOL_LIST_ISSUE_MILESTONE_EVENTS = create_tool(
    "gitlab_list_issue_milestone_events",
    "List milestone events for an issue",
    {"id": {"type": "string"}, "issue_iid": {"type": "integer"}},
    ["id", "issue_iid"],
)

TOOL_LIST_MR_MILESTONE_EVENTS = create_tool(
    "gitlab_list_merge_request_milestone_events",
    "List milestone events for a merge request",
    {"id": {"type": "string"}, "mr_iid": {"type": "integer"}},
    ["id", "mr_iid"],
)

# =============================================================================
# Personal Access Tokens Tools
# =============================================================================

TOOL_LIST_PERSONAL_ACCESS_TOKENS = create_tool(
    "gitlab_list_personal_access_tokens",
    "List personal access tokens (current user or admin)",
    {
        "user_id": {"type": "integer", "description": "Filter by user ID (admin only)"},
        "state": {"type": "string", "enum": ["active", "inactive"]},
        "per_page": {"type": "integer", "default": 20},
    },
)

TOOL_GET_PERSONAL_ACCESS_TOKEN = create_tool(
    "gitlab_get_personal_access_token",
    "Get personal access token details",
    {"token_id": {"type": "integer"}},
    ["token_id"],
)

TOOL_REVOKE_PERSONAL_ACCESS_TOKEN = create_tool(
    "gitlab_revoke_personal_access_token",
    "Revoke a personal access token",
    {"token_id": {"type": "integer"}},
    ["token_id"],
)

# =============================================================================
# Group Access Tokens Tools
# =============================================================================

TOOL_LIST_GROUP_ACCESS_TOKENS = create_tool(
    "gitlab_list_group_access_tokens",
    "List group access tokens",
    {"id": {"type": "string"}},
    ["id"],
)

TOOL_CREATE_GROUP_ACCESS_TOKEN = create_tool(
    "gitlab_create_group_access_token",
    "Create a group access token",
    {
        "id": {"type": "string"},
        "name": {"type": "string"},
        "scopes": {"type": "array", "items": {"type": "string"}},
        "access_level": {"type": "integer"},
        "expires_at": {"type": "string"},
    },
    ["id", "name", "scopes"],
)

TOOL_REVOKE_GROUP_ACCESS_TOKEN = create_tool(
    "gitlab_revoke_group_access_token",
    "Revoke a group access token",
    {"id": {"type": "string"}, "token_id": {"type": "integer"}},
    ["id", "token_id"],
)

# =============================================================================
# Audit Events Tools (Premium)
# =============================================================================

TOOL_LIST_PROJECT_AUDIT_EVENTS = create_tool(
    "gitlab_list_project_audit_events",
    "List project audit events (Premium)",
    {
        "id": {"type": "string"},
        "created_after": {"type": "string", "description": "ISO 8601 date"},
        "created_before": {"type": "string"},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id"],
)

TOOL_GET_PROJECT_AUDIT_EVENT = create_tool(
    "gitlab_get_project_audit_event",
    "Get project audit event details (Premium)",
    {"id": {"type": "string"}, "audit_event_id": {"type": "integer"}},
    ["id", "audit_event_id"],
)

TOOL_LIST_GROUP_AUDIT_EVENTS = create_tool(
    "gitlab_list_group_audit_events",
    "List group audit events (Premium)",
    {
        "id": {"type": "string"},
        "created_after": {"type": "string"},
        "created_before": {"type": "string"},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id"],
)

TOOL_LIST_INSTANCE_AUDIT_EVENTS = create_tool(
    "gitlab_list_instance_audit_events",
    "List instance audit events (Premium, admin only)",
    {
        "created_after": {"type": "string"},
        "created_before": {"type": "string"},
        "per_page": {"type": "integer", "default": 20},
    },
)

# =============================================================================
# Feature Flags Tools
# =============================================================================

TOOL_LIST_FEATURE_FLAGS = create_tool(
    "gitlab_list_feature_flags",
    "List project feature flags",
    {
        "id": {"type": "string"},
        "scope": {"type": "string", "enum": ["enabled", "disabled"]},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id"],
)

TOOL_GET_FEATURE_FLAG = create_tool(
    "gitlab_get_feature_flag",
    "Get feature flag details",
    {"id": {"type": "string"}, "name": {"type": "string"}},
    ["id", "name"],
)

TOOL_CREATE_FEATURE_FLAG = create_tool(
    "gitlab_create_feature_flag",
    "Create a feature flag",
    {
        "id": {"type": "string"},
        "name": {"type": "string"},
        "description": {"type": "string"},
        "active": {"type": "boolean"},
        "strategies": {"type": "array", "items": {"type": "object"}},
    },
    ["id", "name"],
)

TOOL_UPDATE_FEATURE_FLAG = create_tool(
    "gitlab_update_feature_flag",
    "Update a feature flag",
    {
        "id": {"type": "string"},
        "name": {"type": "string"},
        "description": {"type": "string"},
        "active": {"type": "boolean"},
    },
    ["id", "name"],
)

TOOL_DELETE_FEATURE_FLAG = create_tool(
    "gitlab_delete_feature_flag",
    "Delete a feature flag",
    {"id": {"type": "string"}, "name": {"type": "string"}},
    ["id", "name"],
)

# =============================================================================
# Cluster Agents Tools
# =============================================================================

TOOL_LIST_CLUSTER_AGENTS = create_tool(
    "gitlab_list_cluster_agents",
    "List project cluster agents",
    {"id": {"type": "string"}, "per_page": {"type": "integer", "default": 20}},
    ["id"],
)

TOOL_GET_CLUSTER_AGENT = create_tool(
    "gitlab_get_cluster_agent",
    "Get cluster agent details",
    {"id": {"type": "string"}, "agent_id": {"type": "integer"}},
    ["id", "agent_id"],
)

TOOL_CREATE_CLUSTER_AGENT = create_tool(
    "gitlab_create_cluster_agent",
    "Create a cluster agent",
    {"id": {"type": "string"}, "name": {"type": "string"}},
    ["id", "name"],
)

TOOL_DELETE_CLUSTER_AGENT = create_tool(
    "gitlab_delete_cluster_agent",
    "Delete a cluster agent",
    {"id": {"type": "string"}, "agent_id": {"type": "integer"}},
    ["id", "agent_id"],
)

TOOL_LIST_AGENT_TOKENS = create_tool(
    "gitlab_list_cluster_agent_tokens",
    "List cluster agent tokens",
    {"id": {"type": "string"}, "agent_id": {"type": "integer"}},
    ["id", "agent_id"],
)

TOOL_CREATE_AGENT_TOKEN = create_tool(
    "gitlab_create_cluster_agent_token",
    "Create a cluster agent token",
    {
        "id": {"type": "string"},
        "agent_id": {"type": "integer"},
        "name": {"type": "string"},
        "description": {"type": "string"},
    },
    ["id", "agent_id", "name"],
)

TOOL_REVOKE_AGENT_TOKEN = create_tool(
    "gitlab_revoke_cluster_agent_token",
    "Revoke a cluster agent token",
    {
        "id": {"type": "string"},
        "agent_id": {"type": "integer"},
        "token_id": {"type": "integer"},
    },
    ["id", "agent_id", "token_id"],
)

# =============================================================================
# Pages Domains Tools
# =============================================================================

TOOL_LIST_PAGES_DOMAINS = create_tool(
    "gitlab_list_pages_domains",
    "List project pages domains",
    {"id": {"type": "string"}},
    ["id"],
)

TOOL_GET_PAGES_DOMAIN = create_tool(
    "gitlab_get_pages_domain",
    "Get pages domain details",
    {"id": {"type": "string"}, "domain": {"type": "string"}},
    ["id", "domain"],
)

TOOL_CREATE_PAGES_DOMAIN = create_tool(
    "gitlab_create_pages_domain",
    "Create a pages domain",
    {
        "id": {"type": "string"},
        "domain": {"type": "string"},
        "certificate": {"type": "string"},
        "key": {"type": "string"},
    },
    ["id", "domain"],
)

TOOL_UPDATE_PAGES_DOMAIN = create_tool(
    "gitlab_update_pages_domain",
    "Update a pages domain",
    {
        "id": {"type": "string"},
        "domain": {"type": "string"},
        "certificate": {"type": "string"},
        "key": {"type": "string"},
    },
    ["id", "domain"],
)

TOOL_DELETE_PAGES_DOMAIN = create_tool(
    "gitlab_delete_pages_domain",
    "Delete a pages domain",
    {"id": {"type": "string"}, "domain": {"type": "string"}},
    ["id", "domain"],
)

# =============================================================================
# Group Badges Tools
# =============================================================================

TOOL_LIST_GROUP_BADGES = create_tool(
    "gitlab_list_group_badges",
    "List group badges",
    {"id": {"type": "string"}},
    ["id"],
)

TOOL_CREATE_GROUP_BADGE = create_tool(
    "gitlab_create_group_badge",
    "Create a group badge",
    {
        "id": {"type": "string"},
        "link_url": {"type": "string"},
        "image_url": {"type": "string"},
        "name": {"type": "string"},
    },
    ["id", "link_url", "image_url"],
)

TOOL_DELETE_GROUP_BADGE = create_tool(
    "gitlab_delete_group_badge",
    "Delete a group badge",
    {"id": {"type": "string"}, "badge_id": {"type": "integer"}},
    ["id", "badge_id"],
)

# =============================================================================
# Merge Trains Tools (Premium)
# =============================================================================

TOOL_LIST_MERGE_TRAINS = create_tool(
    "gitlab_list_merge_trains",
    "List merge trains for a project (Premium)",
    {
        "id": {"type": "string"},
        "scope": {"type": "string", "enum": ["active", "complete"]},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id"],
)

TOOL_GET_MERGE_TRAIN = create_tool(
    "gitlab_get_merge_train",
    "Get merge train for a MR (Premium)",
    {"id": {"type": "string"}, "mr_iid": {"type": "integer"}},
    ["id", "mr_iid"],
)

TOOL_ADD_TO_MERGE_TRAIN = create_tool(
    "gitlab_add_to_merge_train",
    "Add MR to merge train (Premium)",
    {
        "id": {"type": "string"},
        "mr_iid": {"type": "integer"},
        "when_pipeline_succeeds": {"type": "boolean"},
        "squash": {"type": "boolean"},
    },
    ["id", "mr_iid"],
)

# =============================================================================
# Group Hooks Tools
# =============================================================================

TOOL_LIST_GROUP_HOOKS = create_tool(
    "gitlab_list_group_hooks",
    "List group webhooks",
    {"id": {"type": "string"}},
    ["id"],
)

TOOL_GET_GROUP_HOOK = create_tool(
    "gitlab_get_group_hook",
    "Get group webhook details",
    {"id": {"type": "string"}, "hook_id": {"type": "integer"}},
    ["id", "hook_id"],
)

TOOL_CREATE_GROUP_HOOK = create_tool(
    "gitlab_create_group_hook",
    "Create a group webhook",
    {
        "id": {"type": "string"},
        "url": {"type": "string"},
        "push_events": {"type": "boolean"},
        "merge_requests_events": {"type": "boolean"},
        "issues_events": {"type": "boolean"},
        "confidential_issues_events": {"type": "boolean"},
        "tag_push_events": {"type": "boolean"},
        "note_events": {"type": "boolean"},
        "job_events": {"type": "boolean"},
        "pipeline_events": {"type": "boolean"},
        "wiki_page_events": {"type": "boolean"},
        "deployment_events": {"type": "boolean"},
        "releases_events": {"type": "boolean"},
        "enable_ssl_verification": {"type": "boolean"},
        "token": {"type": "string"},
    },
    ["id", "url"],
)

TOOL_DELETE_GROUP_HOOK = create_tool(
    "gitlab_delete_group_hook",
    "Delete a group webhook",
    {"id": {"type": "string"}, "hook_id": {"type": "integer"}},
    ["id", "hook_id"],
)

# =============================================================================
# Group Labels Tools
# =============================================================================

TOOL_LIST_GROUP_LABELS = create_tool(
    "gitlab_list_group_labels",
    "List group labels",
    {"id": {"type": "string"}, "per_page": {"type": "integer", "default": 20}},
    ["id"],
)

TOOL_CREATE_GROUP_LABEL = create_tool(
    "gitlab_create_group_label",
    "Create a group label",
    {
        "id": {"type": "string"},
        "name": {"type": "string"},
        "color": {"type": "string"},
        "description": {"type": "string"},
    },
    ["id", "name", "color"],
)

TOOL_DELETE_GROUP_LABEL = create_tool(
    "gitlab_delete_group_label",
    "Delete a group label",
    {"id": {"type": "string"}, "name": {"type": "string"}},
    ["id", "name"],
)

# =============================================================================
# Group Milestones Tools
# =============================================================================

TOOL_LIST_GROUP_MILESTONES = create_tool(
    "gitlab_list_group_milestones",
    "List group milestones",
    {
        "id": {"type": "string"},
        "state": {"type": "string", "enum": ["active", "closed"]},
        "search": {"type": "string"},
        "per_page": {"type": "integer", "default": 20},
    },
    ["id"],
)

TOOL_GET_GROUP_MILESTONE = create_tool(
    "gitlab_get_group_milestone",
    "Get group milestone details",
    {"id": {"type": "string"}, "milestone_id": {"type": "integer"}},
    ["id", "milestone_id"],
)

TOOL_CREATE_GROUP_MILESTONE = create_tool(
    "gitlab_create_group_milestone",
    "Create a group milestone",
    {
        "id": {"type": "string"},
        "title": {"type": "string"},
        "description": {"type": "string"},
        "due_date": {"type": "string"},
        "start_date": {"type": "string"},
    },
    ["id", "title"],
)

# =============================================================================
# Personal Snippets Tools
# =============================================================================

TOOL_LIST_PERSONAL_SNIPPETS = create_tool(
    "gitlab_list_personal_snippets",
    "List current user's personal snippets",
    {"per_page": {"type": "integer", "default": 20}},
)

TOOL_GET_PERSONAL_SNIPPET = create_tool(
    "gitlab_get_personal_snippet",
    "Get personal snippet details",
    {"snippet_id": {"type": "integer"}},
    ["snippet_id"],
)

TOOL_CREATE_PERSONAL_SNIPPET = create_tool(
    "gitlab_create_personal_snippet",
    "Create a personal snippet",
    {
        "title": {"type": "string"},
        "file_name": {"type": "string"},
        "content": {"type": "string"},
        "visibility": {"type": "string", "enum": ["private", "internal", "public"]},
        "description": {"type": "string"},
    },
    ["title", "file_name", "content"],
)

TOOL_DELETE_PERSONAL_SNIPPET = create_tool(
    "gitlab_delete_personal_snippet",
    "Delete a personal snippet",
    {"snippet_id": {"type": "integer"}},
    ["snippet_id"],
)

# =============================================================================
# Application Settings Tools (Admin)
# =============================================================================

TOOL_GET_APPLICATION_SETTINGS = create_tool(
    "gitlab_get_application_settings",
    "Get GitLab application settings (admin only)",
    {},
)

TOOL_UPDATE_APPLICATION_SETTINGS = create_tool(
    "gitlab_update_application_settings",
    "Update GitLab application settings (admin only)",
    {
        "default_branch_protection": {"type": "integer"},
        "default_project_visibility": {"type": "string"},
        "default_group_visibility": {"type": "string"},
        "signup_enabled": {"type": "boolean"},
    },
)

# =============================================================================
# License Tools (Admin)
# =============================================================================

TOOL_GET_LICENSE = create_tool(
    "gitlab_get_license",
    "Get current license information (admin only)",
    {},
)

TOOL_LIST_LICENSE_HISTORY = create_tool(
    "gitlab_list_license_history",
    "List license history (admin only)",
    {},
)

# =============================================================================
# Statistics Tools
# =============================================================================

TOOL_GET_PROJECT_STATISTICS = create_tool(
    "gitlab_get_project_statistics",
    "Get project statistics",
    {"id": {"type": "string"}},
    ["id"],
)

TOOL_GET_PROJECT_LANGUAGES = create_tool(
    "gitlab_get_project_languages",
    "Get project languages breakdown",
    {"id": {"type": "string"}},
    ["id"],
)

# =============================================================================
# All Tools List
# =============================================================================

ALL_TOOLS: list[Tool] = [
    # Projects
    TOOL_LIST_PROJECTS, TOOL_GET_PROJECT, TOOL_CREATE_PROJECT, TOOL_UPDATE_PROJECT,
    TOOL_DELETE_PROJECT, TOOL_FORK_PROJECT, TOOL_STAR_PROJECT, TOOL_UNSTAR_PROJECT,
    TOOL_ARCHIVE_PROJECT, TOOL_UNARCHIVE_PROJECT,
    # Project Import/Export
    TOOL_EXPORT_PROJECT, TOOL_GET_EXPORT_STATUS, TOOL_GET_IMPORT_STATUS,
    # Project Statistics
    TOOL_GET_PROJECT_STATISTICS, TOOL_GET_PROJECT_LANGUAGES,
    # Project Forks
    TOOL_LIST_PROJECT_FORKS,
    # Groups
    TOOL_LIST_GROUPS, TOOL_GET_GROUP, TOOL_CREATE_GROUP, TOOL_UPDATE_GROUP,
    TOOL_DELETE_GROUP, TOOL_LIST_GROUP_MEMBERS, TOOL_ADD_GROUP_MEMBER,
    # Group Variables
    TOOL_LIST_GROUP_VARIABLES, TOOL_GET_GROUP_VARIABLE, TOOL_CREATE_GROUP_VARIABLE,
    TOOL_UPDATE_GROUP_VARIABLE, TOOL_DELETE_GROUP_VARIABLE,
    # Group Hooks
    TOOL_LIST_GROUP_HOOKS, TOOL_GET_GROUP_HOOK, TOOL_CREATE_GROUP_HOOK, TOOL_DELETE_GROUP_HOOK,
    # Group Labels
    TOOL_LIST_GROUP_LABELS, TOOL_CREATE_GROUP_LABEL, TOOL_DELETE_GROUP_LABEL,
    # Group Milestones
    TOOL_LIST_GROUP_MILESTONES, TOOL_GET_GROUP_MILESTONE, TOOL_CREATE_GROUP_MILESTONE,
    # Group Badges
    TOOL_LIST_GROUP_BADGES, TOOL_CREATE_GROUP_BADGE, TOOL_DELETE_GROUP_BADGE,
    # Group Access Tokens
    TOOL_LIST_GROUP_ACCESS_TOKENS, TOOL_CREATE_GROUP_ACCESS_TOKEN, TOOL_REVOKE_GROUP_ACCESS_TOKEN,
    # Epics (Premium)
    TOOL_LIST_GROUP_EPICS, TOOL_GET_EPIC, TOOL_CREATE_EPIC, TOOL_UPDATE_EPIC, TOOL_DELETE_EPIC,
    TOOL_LIST_EPIC_ISSUES, TOOL_ADD_EPIC_ISSUE, TOOL_REMOVE_EPIC_ISSUE,
    TOOL_LIST_EPIC_NOTES, TOOL_CREATE_EPIC_NOTE,
    TOOL_LIST_EPIC_DISCUSSIONS, TOOL_CREATE_EPIC_DISCUSSION,
    TOOL_LIST_RELATED_EPICS,
    # Merge Requests
    TOOL_LIST_MERGE_REQUESTS, TOOL_GET_MERGE_REQUEST, TOOL_CREATE_MERGE_REQUEST,
    TOOL_UPDATE_MERGE_REQUEST, TOOL_ACCEPT_MERGE_REQUEST, TOOL_MR_CHANGES,
    TOOL_MR_COMMITS, TOOL_MR_APPROVE,
    TOOL_LIST_MR_NOTES, TOOL_CREATE_MR_NOTE, TOOL_UPDATE_MR_NOTE, TOOL_DELETE_MR_NOTE,
    # MR Approvals
    TOOL_GET_MR_APPROVALS, TOOL_GET_MR_APPROVAL_RULES, TOOL_UNAPPROVE_MR, TOOL_REBASE_MR,
    # MR Discussions
    TOOL_LIST_MR_DISCUSSIONS, TOOL_CREATE_MR_DISCUSSION, TOOL_RESOLVE_MR_DISCUSSION,
    TOOL_ADD_MR_DISCUSSION_NOTE,
    # MR Diffs
    TOOL_LIST_MR_DIFFS, TOOL_GET_MR_DIFF,
    # MR Related
    TOOL_LIST_MR_RELATED_ISSUES,
    # MR Award Emojis
    TOOL_LIST_MR_AWARD_EMOJIS, TOOL_CREATE_MR_AWARD_EMOJI, TOOL_DELETE_MR_AWARD_EMOJI,
    # MR Time Tracking
    TOOL_GET_MR_TIME_STATS, TOOL_ADD_MR_TIME_SPENT,
    # MR Todo
    TOOL_CREATE_MR_TODO,
    # MR Pipelines
    TOOL_LIST_MR_PIPELINES, TOOL_CREATE_MR_PIPELINE,
    # MR Reviewers
    TOOL_LIST_MR_REVIEWERS, TOOL_ADD_MR_REVIEWER,
    # MR Resource Events
    TOOL_LIST_MR_LABEL_EVENTS, TOOL_LIST_MR_STATE_EVENTS, TOOL_LIST_MR_MILESTONE_EVENTS,
    # Merge Trains (Premium)
    TOOL_LIST_MERGE_TRAINS, TOOL_GET_MERGE_TRAIN, TOOL_ADD_TO_MERGE_TRAIN,
    # Issues
    TOOL_LIST_ISSUES, TOOL_GET_ISSUE, TOOL_CREATE_ISSUE, TOOL_UPDATE_ISSUE, TOOL_DELETE_ISSUE,
    TOOL_LIST_ISSUE_NOTES, TOOL_CREATE_ISSUE_NOTE,
    # Issue Discussions
    TOOL_LIST_ISSUE_DISCUSSIONS, TOOL_CREATE_ISSUE_DISCUSSION,
    # Issue Links
    TOOL_LIST_ISSUE_LINKS, TOOL_CREATE_ISSUE_LINK, TOOL_DELETE_ISSUE_LINK,
    # Issue Award Emojis
    TOOL_LIST_ISSUE_AWARD_EMOJIS, TOOL_CREATE_ISSUE_AWARD_EMOJI,
    # Issue Time Tracking
    TOOL_GET_ISSUE_TIME_STATS, TOOL_SET_ISSUE_TIME_ESTIMATE,
    TOOL_ADD_ISSUE_TIME_SPENT, TOOL_RESET_ISSUE_TIME_SPENT,
    # Issue Todo
    TOOL_CREATE_ISSUE_TODO,
    # Issue Resource Events
    TOOL_LIST_ISSUE_LABEL_EVENTS, TOOL_LIST_ISSUE_STATE_EVENTS, TOOL_LIST_ISSUE_MILESTONE_EVENTS,
    # Pipelines
    TOOL_LIST_PIPELINES, TOOL_GET_PIPELINE, TOOL_CREATE_PIPELINE,
    TOOL_RETRY_PIPELINE, TOOL_CANCEL_PIPELINE, TOOL_DELETE_PIPELINE,
    # Pipeline Schedules
    TOOL_LIST_PIPELINE_SCHEDULES, TOOL_GET_PIPELINE_SCHEDULE, TOOL_CREATE_PIPELINE_SCHEDULE,
    TOOL_UPDATE_PIPELINE_SCHEDULE, TOOL_DELETE_PIPELINE_SCHEDULE, TOOL_RUN_PIPELINE_SCHEDULE,
    TOOL_LIST_SCHEDULE_VARIABLES, TOOL_CREATE_SCHEDULE_VARIABLE,
    # Pipeline Triggers
    TOOL_LIST_TRIGGERS, TOOL_GET_TRIGGER, TOOL_CREATE_TRIGGER,
    TOOL_UPDATE_TRIGGER, TOOL_DELETE_TRIGGER, TOOL_RUN_TRIGGER,
    # Jobs
    TOOL_LIST_JOBS, TOOL_LIST_PIPELINE_JOBS, TOOL_GET_JOB,
    TOOL_RETRY_JOB, TOOL_CANCEL_JOB, TOOL_GET_JOB_TRACE,
    # Branches
    TOOL_LIST_BRANCHES, TOOL_GET_BRANCH, TOOL_CREATE_BRANCH, TOOL_DELETE_BRANCH,
    # Protected Branches
    TOOL_LIST_PROTECTED_BRANCHES, TOOL_GET_PROTECTED_BRANCH,
    TOOL_PROTECT_BRANCH, TOOL_UNPROTECT_BRANCH,
    # Commits
    TOOL_LIST_COMMITS, TOOL_GET_COMMIT, TOOL_GET_COMMIT_DIFF, TOOL_CREATE_COMMIT,
    TOOL_CHERRY_PICK_COMMIT, TOOL_REVERT_COMMIT,
    TOOL_LIST_COMMIT_STATUSES, TOOL_CREATE_COMMIT_STATUS,
    TOOL_GET_COMMIT_REFS, TOOL_GET_COMMIT_COMMENTS, TOOL_CREATE_COMMIT_COMMENT,
    # Files
    TOOL_GET_FILE, TOOL_CREATE_FILE, TOOL_UPDATE_FILE, TOOL_DELETE_FILE, TOOL_LIST_REPOSITORY_TREE,
    # File Blame
    TOOL_GET_FILE_BLAME,
    # Repository
    TOOL_COMPARE_REPOSITORY, TOOL_GET_REPOSITORY_CONTRIBUTORS, TOOL_GET_REPOSITORY_ARCHIVE,
    # Tags
    TOOL_LIST_TAGS, TOOL_CREATE_TAG, TOOL_DELETE_TAG,
    # Protected Tags
    TOOL_LIST_PROTECTED_TAGS, TOOL_PROTECT_TAG, TOOL_UNPROTECT_TAG,
    # Releases
    TOOL_LIST_RELEASES, TOOL_CREATE_RELEASE, TOOL_GET_RELEASE,
    TOOL_UPDATE_RELEASE, TOOL_DELETE_RELEASE,
    # Users
    TOOL_LIST_USERS, TOOL_GET_USER, TOOL_GET_CURRENT_USER,
    # Personal Access Tokens
    TOOL_LIST_PERSONAL_ACCESS_TOKENS, TOOL_GET_PERSONAL_ACCESS_TOKEN, TOOL_REVOKE_PERSONAL_ACCESS_TOKEN,
    # Variables
    TOOL_LIST_PROJECT_VARIABLES, TOOL_GET_PROJECT_VARIABLE,
    TOOL_CREATE_PROJECT_VARIABLE, TOOL_DELETE_PROJECT_VARIABLE,
    # Project Members
    TOOL_LIST_PROJECT_MEMBERS, TOOL_GET_PROJECT_MEMBER, TOOL_ADD_PROJECT_MEMBER,
    TOOL_UPDATE_PROJECT_MEMBER, TOOL_REMOVE_PROJECT_MEMBER,
    # Project Access Tokens
    TOOL_LIST_PROJECT_ACCESS_TOKENS, TOOL_CREATE_PROJECT_ACCESS_TOKEN,
    TOOL_REVOKE_PROJECT_ACCESS_TOKEN,
    # Deploy Keys
    TOOL_LIST_DEPLOY_KEYS, TOOL_GET_DEPLOY_KEY, TOOL_CREATE_DEPLOY_KEY, TOOL_DELETE_DEPLOY_KEY,
    # Deploy Tokens
    TOOL_LIST_PROJECT_DEPLOY_TOKENS, TOOL_CREATE_PROJECT_DEPLOY_TOKEN,
    TOOL_DELETE_PROJECT_DEPLOY_TOKEN,
    # Environments
    TOOL_LIST_ENVIRONMENTS, TOOL_GET_ENVIRONMENT, TOOL_CREATE_ENVIRONMENT,
    TOOL_UPDATE_ENVIRONMENT, TOOL_DELETE_ENVIRONMENT, TOOL_STOP_ENVIRONMENT,
    # Deployments
    TOOL_LIST_DEPLOYMENTS, TOOL_GET_DEPLOYMENT,
    # Runners
    TOOL_LIST_RUNNERS, TOOL_GET_RUNNER, TOOL_LIST_PROJECT_RUNNERS,
    # Hooks
    TOOL_LIST_PROJECT_HOOKS, TOOL_CREATE_PROJECT_HOOK, TOOL_DELETE_PROJECT_HOOK,
    # System Hooks
    TOOL_LIST_SYSTEM_HOOKS, TOOL_CREATE_SYSTEM_HOOK, TOOL_DELETE_SYSTEM_HOOK,
    # Labels
    TOOL_LIST_PROJECT_LABELS, TOOL_CREATE_PROJECT_LABEL,
    # Badges
    TOOL_LIST_PROJECT_BADGES, TOOL_CREATE_PROJECT_BADGE, TOOL_DELETE_PROJECT_BADGE,
    # Milestones
    TOOL_LIST_MILESTONES, TOOL_CREATE_MILESTONE,
    # Boards
    TOOL_LIST_PROJECT_BOARDS, TOOL_GET_PROJECT_BOARD, TOOL_CREATE_PROJECT_BOARD, TOOL_DELETE_PROJECT_BOARD,
    TOOL_LIST_BOARD_LISTS, TOOL_CREATE_BOARD_LIST, TOOL_DELETE_BOARD_LIST,
    TOOL_LIST_GROUP_BOARDS, TOOL_GET_GROUP_BOARD,
    # Snippets
    TOOL_LIST_PROJECT_SNIPPETS, TOOL_GET_PROJECT_SNIPPET, TOOL_CREATE_PROJECT_SNIPPET,
    TOOL_UPDATE_PROJECT_SNIPPET, TOOL_DELETE_PROJECT_SNIPPET, TOOL_GET_SNIPPET_CONTENT,
    # Personal Snippets
    TOOL_LIST_PERSONAL_SNIPPETS, TOOL_GET_PERSONAL_SNIPPET, TOOL_CREATE_PERSONAL_SNIPPET,
    TOOL_DELETE_PERSONAL_SNIPPET,
    # Wiki
    TOOL_LIST_WIKI_PAGES, TOOL_GET_WIKI_PAGE, TOOL_CREATE_WIKI_PAGE,
    TOOL_UPDATE_WIKI_PAGE, TOOL_DELETE_WIKI_PAGE,
    # Container Registry
    TOOL_LIST_REGISTRY_REPOSITORIES, TOOL_DELETE_REGISTRY_REPOSITORY,
    TOOL_LIST_REGISTRY_TAGS, TOOL_GET_REGISTRY_TAG,
    TOOL_DELETE_REGISTRY_TAG, TOOL_DELETE_REGISTRY_TAGS_BULK,
    # Packages
    TOOL_LIST_PACKAGES, TOOL_GET_PACKAGE, TOOL_DELETE_PACKAGE, TOOL_LIST_PACKAGE_FILES,
    # Todos
    TOOL_LIST_TODOS, TOOL_MARK_TODO_DONE, TOOL_MARK_ALL_TODOS_DONE,
    # Search
    TOOL_SEARCH_GLOBAL, TOOL_SEARCH_PROJECT, TOOL_SEARCH_GROUP,
    # Namespaces
    TOOL_LIST_NAMESPACES, TOOL_GET_NAMESPACE,
    # Events
    TOOL_LIST_PROJECT_EVENTS, TOOL_LIST_USER_EVENTS,
    # Audit Events (Premium)
    TOOL_LIST_PROJECT_AUDIT_EVENTS, TOOL_GET_PROJECT_AUDIT_EVENT,
    TOOL_LIST_GROUP_AUDIT_EVENTS, TOOL_LIST_INSTANCE_AUDIT_EVENTS,
    # Feature Flags
    TOOL_LIST_FEATURE_FLAGS, TOOL_GET_FEATURE_FLAG, TOOL_CREATE_FEATURE_FLAG,
    TOOL_UPDATE_FEATURE_FLAG, TOOL_DELETE_FEATURE_FLAG,
    # Cluster Agents
    TOOL_LIST_CLUSTER_AGENTS, TOOL_GET_CLUSTER_AGENT, TOOL_CREATE_CLUSTER_AGENT, TOOL_DELETE_CLUSTER_AGENT,
    TOOL_LIST_AGENT_TOKENS, TOOL_CREATE_AGENT_TOKEN, TOOL_REVOKE_AGENT_TOKEN,
    # Pages Domains
    TOOL_LIST_PAGES_DOMAINS, TOOL_GET_PAGES_DOMAIN, TOOL_CREATE_PAGES_DOMAIN,
    TOOL_UPDATE_PAGES_DOMAIN, TOOL_DELETE_PAGES_DOMAIN,
    # Application Settings (Admin)
    TOOL_GET_APPLICATION_SETTINGS, TOOL_UPDATE_APPLICATION_SETTINGS,
    # License (Admin)
    TOOL_GET_LICENSE, TOOL_LIST_LICENSE_HISTORY,
]
