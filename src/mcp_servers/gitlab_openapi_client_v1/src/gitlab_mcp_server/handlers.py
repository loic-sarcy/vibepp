"""Tool handlers that execute GitLab API calls."""

from __future__ import annotations

import base64
from typing import Any

from .client import GitLabClient


class ToolHandler:
    """Handler for executing GitLab API tools.

    Maps tool names to their corresponding API calls and handles
    parameter transformation.
    """

    def __init__(self, client: GitLabClient) -> None:
        """Initialize the tool handler.

        Args:
            client: GitLab API client instance
        """
        self._client = client

    async def execute(self, tool_name: str, arguments: dict[str, Any]) -> Any:
        """Execute a tool by name with given arguments.

        Args:
            tool_name: Name of the tool to execute
            arguments: Tool arguments

        Returns:
            Tool execution result

        Raises:
            ValueError: If the tool name is not recognized
        """
        handler_method = getattr(self, f"_handle_{tool_name}", None)
        if handler_method is None:
            raise ValueError(f"Unknown tool: {tool_name}")

        return await handler_method(arguments)

    # =========================================================================
    # Project Handlers
    # =========================================================================

    async def _handle_gitlab_list_projects(self, args: dict[str, Any]) -> Any:
        """List projects."""
        params = {k: v for k, v in args.items() if v is not None}
        return await self._client.get("/projects", params=params)

    async def _handle_gitlab_get_project(self, args: dict[str, Any]) -> Any:
        """Get a project."""
        project_id = self._client.encode_path_param(args["id"])
        return await self._client.get(f"/projects/{project_id}")

    async def _handle_gitlab_create_project(self, args: dict[str, Any]) -> Any:
        """Create a new project."""
        return await self._client.post("/projects", data=args)

    # =========================================================================
    # Branch Handlers
    # =========================================================================

    async def _handle_gitlab_list_branches(self, args: dict[str, Any]) -> Any:
        """List branches."""
        project_id = self._client.encode_path_param(args.pop("id"))
        params = {k: v for k, v in args.items() if v is not None}
        return await self._client.get(
            f"/projects/{project_id}/repository/branches",
            params=params,
        )

    async def _handle_gitlab_get_branch(self, args: dict[str, Any]) -> Any:
        """Get a branch."""
        project_id = self._client.encode_path_param(args["id"])
        branch = self._client.encode_path_param(args["branch"])
        return await self._client.get(
            f"/projects/{project_id}/repository/branches/{branch}"
        )

    async def _handle_gitlab_create_branch(self, args: dict[str, Any]) -> Any:
        """Create a branch."""
        project_id = self._client.encode_path_param(args["id"])
        params = {"branch": args["branch"], "ref": args["ref"]}
        return await self._client.post(
            f"/projects/{project_id}/repository/branches",
            params=params,
        )

    async def _handle_gitlab_delete_branch(self, args: dict[str, Any]) -> Any:
        """Delete a branch."""
        project_id = self._client.encode_path_param(args["id"])
        branch = self._client.encode_path_param(args["branch"])
        return await self._client.delete(
            f"/projects/{project_id}/repository/branches/{branch}"
        )

    # =========================================================================
    # Merge Request Handlers
    # =========================================================================

    async def _handle_gitlab_list_merge_requests(self, args: dict[str, Any]) -> Any:
        """List merge requests."""
        project_id = self._client.encode_path_param(args.pop("id"))
        params = {k: v for k, v in args.items() if v is not None}
        return await self._client.get(
            f"/projects/{project_id}/merge_requests",
            params=params,
        )

    async def _handle_gitlab_get_merge_request(self, args: dict[str, Any]) -> Any:
        """Get a merge request."""
        project_id = self._client.encode_path_param(args["id"])
        mr_iid = args["merge_request_iid"]
        return await self._client.get(
            f"/projects/{project_id}/merge_requests/{mr_iid}"
        )

    async def _handle_gitlab_create_merge_request(self, args: dict[str, Any]) -> Any:
        """Create a merge request."""
        project_id = self._client.encode_path_param(args.pop("id"))
        return await self._client.post(
            f"/projects/{project_id}/merge_requests",
            data=args,
        )

    async def _handle_gitlab_update_merge_request(self, args: dict[str, Any]) -> Any:
        """Update a merge request."""
        project_id = self._client.encode_path_param(args.pop("id"))
        mr_iid = args.pop("merge_request_iid")
        data = {k: v for k, v in args.items() if v is not None}
        return await self._client.put(
            f"/projects/{project_id}/merge_requests/{mr_iid}",
            data=data,
        )

    async def _handle_gitlab_accept_merge_request(self, args: dict[str, Any]) -> Any:
        """Accept a merge request."""
        project_id = self._client.encode_path_param(args.pop("id"))
        mr_iid = args.pop("merge_request_iid")
        data = {k: v for k, v in args.items() if v is not None}
        return await self._client.put(
            f"/projects/{project_id}/merge_requests/{mr_iid}/merge",
            data=data,
        )

    async def _handle_gitlab_delete_merge_request(self, args: dict[str, Any]) -> Any:
        """Delete a merge request."""
        project_id = self._client.encode_path_param(args["id"])
        mr_iid = args["merge_request_iid"]
        return await self._client.delete(
            f"/projects/{project_id}/merge_requests/{mr_iid}"
        )

    async def _handle_gitlab_merge_merge_request(self, args: dict[str, Any]) -> Any:
        """Merge a merge request."""
        project_id = self._client.encode_path_param(args.pop("id"))
        mr_iid = args.pop("merge_request_iid")
        data = {k: v for k, v in args.items() if v is not None}
        return await self._client.put(
            f"/projects/{project_id}/merge_requests/{mr_iid}/merge",
            data=data,
        )

    async def _handle_gitlab_get_merge_request_participants(
        self, args: dict[str, Any]
    ) -> Any:
        """Get merge request participants."""
        project_id = self._client.encode_path_param(args["id"])
        mr_iid = args["merge_request_iid"]
        return await self._client.get(
            f"/projects/{project_id}/merge_requests/{mr_iid}/participants"
        )

    async def _handle_gitlab_get_merge_request_reviewers(
        self, args: dict[str, Any]
    ) -> Any:
        """Get merge request reviewers."""
        project_id = self._client.encode_path_param(args["id"])
        mr_iid = args["merge_request_iid"]
        return await self._client.get(
            f"/projects/{project_id}/merge_requests/{mr_iid}/reviewers"
        )

    async def _handle_gitlab_get_merge_request_commits(
        self, args: dict[str, Any]
    ) -> Any:
        """Get merge request commits."""
        project_id = self._client.encode_path_param(args["id"])
        mr_iid = args["merge_request_iid"]
        return await self._client.get(
            f"/projects/{project_id}/merge_requests/{mr_iid}/commits"
        )

    async def _handle_gitlab_list_merge_request_diffs(
        self, args: dict[str, Any]
    ) -> Any:
        """List merge request diffs."""
        project_id = self._client.encode_path_param(args.pop("id"))
        mr_iid = args.pop("merge_request_iid")
        params = {k: v for k, v in args.items() if v is not None}
        return await self._client.get(
            f"/projects/{project_id}/merge_requests/{mr_iid}/diffs",
            params=params,
        )

    async def _handle_gitlab_get_merge_request_changes(
        self, args: dict[str, Any]
    ) -> Any:
        """Get merge request changes."""
        project_id = self._client.encode_path_param(args.pop("id"))
        mr_iid = args.pop("merge_request_iid")
        params = {k: v for k, v in args.items() if v is not None}
        return await self._client.get(
            f"/projects/{project_id}/merge_requests/{mr_iid}/changes",
            params=params,
        )

    async def _handle_gitlab_list_merge_request_pipelines(
        self, args: dict[str, Any]
    ) -> Any:
        """List merge request pipelines."""
        project_id = self._client.encode_path_param(args["id"])
        mr_iid = args["merge_request_iid"]
        return await self._client.get(
            f"/projects/{project_id}/merge_requests/{mr_iid}/pipelines"
        )

    async def _handle_gitlab_create_merge_request_pipeline(
        self, args: dict[str, Any]
    ) -> Any:
        """Create merge request pipeline."""
        project_id = self._client.encode_path_param(args["id"])
        mr_iid = args["merge_request_iid"]
        return await self._client.post(
            f"/projects/{project_id}/merge_requests/{mr_iid}/pipelines"
        )

    async def _handle_gitlab_rebase_merge_request(self, args: dict[str, Any]) -> Any:
        """Rebase a merge request."""
        project_id = self._client.encode_path_param(args.pop("id"))
        mr_iid = args.pop("merge_request_iid")
        data = {k: v for k, v in args.items() if v is not None}
        return await self._client.put(
            f"/projects/{project_id}/merge_requests/{mr_iid}/rebase",
            data=data,
        )

    async def _handle_gitlab_cancel_merge_when_pipeline_succeeds(
        self, args: dict[str, Any]
    ) -> Any:
        """Cancel merge when pipeline succeeds."""
        project_id = self._client.encode_path_param(args["id"])
        mr_iid = args["merge_request_iid"]
        return await self._client.post(
            f"/projects/{project_id}/merge_requests/{mr_iid}/cancel_merge_when_pipeline_succeeds"
        )

    async def _handle_gitlab_merge_to_default_merge_ref_path(
        self, args: dict[str, Any]
    ) -> Any:
        """Merge to default merge ref path."""
        project_id = self._client.encode_path_param(args["id"])
        mr_iid = args["merge_request_iid"]
        return await self._client.get(
            f"/projects/{project_id}/merge_requests/{mr_iid}/merge_ref"
        )

    async def _handle_gitlab_get_merge_request_dependencies(
        self, args: dict[str, Any]
    ) -> Any:
        """Get merge request dependencies."""
        project_id = self._client.encode_path_param(args["id"])
        mr_iid = args["merge_request_iid"]
        return await self._client.get(
            f"/projects/{project_id}/merge_requests/{mr_iid}/blocks"
        )

    async def _handle_gitlab_create_merge_request_dependency(
        self, args: dict[str, Any]
    ) -> Any:
        """Create merge request dependency."""
        project_id = self._client.encode_path_param(args.pop("id"))
        mr_iid = args.pop("merge_request_iid")
        return await self._client.post(
            f"/projects/{project_id}/merge_requests/{mr_iid}/blocks",
            params=args,
        )

    async def _handle_gitlab_delete_merge_request_dependency(
        self, args: dict[str, Any]
    ) -> Any:
        """Delete merge request dependency."""
        project_id = self._client.encode_path_param(args["id"])
        mr_iid = args["merge_request_iid"]
        block_id = args["block_id"]
        return await self._client.delete(
            f"/projects/{project_id}/merge_requests/{mr_iid}/blocks/{block_id}"
        )

    async def _handle_gitlab_get_merge_request_blockees(
        self, args: dict[str, Any]
    ) -> Any:
        """Get merge request blockees."""
        project_id = self._client.encode_path_param(args["id"])
        mr_iid = args["merge_request_iid"]
        return await self._client.get(
            f"/projects/{project_id}/merge_requests/{mr_iid}/blockees"
        )

    async def _handle_gitlab_list_issues_that_close_on_merge(
        self, args: dict[str, Any]
    ) -> Any:
        """List issues that close on merge."""
        project_id = self._client.encode_path_param(args["id"])
        mr_iid = args["merge_request_iid"]
        return await self._client.get(
            f"/projects/{project_id}/merge_requests/{mr_iid}/closes_issues"
        )

    async def _handle_gitlab_list_related_issues(self, args: dict[str, Any]) -> Any:
        """List related issues."""
        project_id = self._client.encode_path_param(args["id"])
        mr_iid = args["merge_request_iid"]
        return await self._client.get(
            f"/projects/{project_id}/merge_requests/{mr_iid}/related_issues"
        )

    async def _handle_gitlab_subscribe_to_merge_request(
        self, args: dict[str, Any]
    ) -> Any:
        """Subscribe to merge request."""
        project_id = self._client.encode_path_param(args["id"])
        mr_iid = args["merge_request_iid"]
        return await self._client.post(
            f"/projects/{project_id}/merge_requests/{mr_iid}/subscribe"
        )

    async def _handle_gitlab_unsubscribe_from_merge_request(
        self, args: dict[str, Any]
    ) -> Any:
        """Unsubscribe from merge request."""
        project_id = self._client.encode_path_param(args["id"])
        mr_iid = args["merge_request_iid"]
        return await self._client.post(
            f"/projects/{project_id}/merge_requests/{mr_iid}/unsubscribe"
        )

    async def _handle_gitlab_create_todo_for_merge_request(
        self, args: dict[str, Any]
    ) -> Any:
        """Create todo for merge request."""
        project_id = self._client.encode_path_param(args["id"])
        mr_iid = args["merge_request_iid"]
        return await self._client.post(
            f"/projects/{project_id}/merge_requests/{mr_iid}/todo"
        )

    async def _handle_gitlab_set_time_estimate_for_merge_request(
        self, args: dict[str, Any]
    ) -> Any:
        """Set time estimate for merge request."""
        project_id = self._client.encode_path_param(args.pop("id"))
        mr_iid = args.pop("merge_request_iid")
        return await self._client.post(
            f"/projects/{project_id}/merge_requests/{mr_iid}/time_estimate",
            params=args,
        )

    async def _handle_gitlab_reset_time_estimate_for_merge_request(
        self, args: dict[str, Any]
    ) -> Any:
        """Reset time estimate for merge request."""
        project_id = self._client.encode_path_param(args["id"])
        mr_iid = args["merge_request_iid"]
        return await self._client.post(
            f"/projects/{project_id}/merge_requests/{mr_iid}/reset_time_estimate"
        )

    async def _handle_gitlab_add_spent_time_for_merge_request(
        self, args: dict[str, Any]
    ) -> Any:
        """Add spent time for merge request."""
        project_id = self._client.encode_path_param(args.pop("id"))
        mr_iid = args.pop("merge_request_iid")
        return await self._client.post(
            f"/projects/{project_id}/merge_requests/{mr_iid}/add_spent_time",
            params=args,
        )

    async def _handle_gitlab_reset_spent_time_for_merge_request(
        self, args: dict[str, Any]
    ) -> Any:
        """Reset spent time for merge request."""
        project_id = self._client.encode_path_param(args["id"])
        mr_iid = args["merge_request_iid"]
        return await self._client.post(
            f"/projects/{project_id}/merge_requests/{mr_iid}/reset_spent_time"
        )

    async def _handle_gitlab_get_time_tracking_stats_for_merge_request(
        self, args: dict[str, Any]
    ) -> Any:
        """Get time tracking stats for merge request."""
        project_id = self._client.encode_path_param(args["id"])
        mr_iid = args["merge_request_iid"]
        return await self._client.get(
            f"/projects/{project_id}/merge_requests/{mr_iid}/time_stats"
        )

    async def _handle_gitlab_get_merge_request_diff_versions(
        self, args: dict[str, Any]
    ) -> Any:
        """Get merge request diff versions."""
        project_id = self._client.encode_path_param(args["id"])
        mr_iid = args["merge_request_iid"]
        return await self._client.get(
            f"/projects/{project_id}/merge_requests/{mr_iid}/versions"
        )

    async def _handle_gitlab_get_single_merge_request_diff_version(
        self, args: dict[str, Any]
    ) -> Any:
        """Get single merge request diff version."""
        project_id = self._client.encode_path_param(args.pop("id"))
        mr_iid = args.pop("merge_request_iid")
        version_id = args.pop("version_id")
        params = {k: v for k, v in args.items() if v is not None}
        return await self._client.get(
            f"/projects/{project_id}/merge_requests/{mr_iid}/versions/{version_id}",
            params=params,
        )

    # =========================================================================
    # Merge Request Notes (Comments) Handlers
    # =========================================================================

    async def _handle_gitlab_list_merge_request_notes(
        self, args: dict[str, Any]
    ) -> Any:
        """List all notes (comments) for a merge request."""
        project_id = self._client.encode_path_param(args.pop("id"))
        mr_iid = args.pop("merge_request_iid")
        params = {k: v for k, v in args.items() if v is not None}
        return await self._client.get(
            f"/projects/{project_id}/merge_requests/{mr_iid}/notes",
            params=params,
        )

    async def _handle_gitlab_get_merge_request_note(
        self, args: dict[str, Any]
    ) -> Any:
        """Get a single note for a merge request."""
        project_id = self._client.encode_path_param(args.pop("id"))
        mr_iid = args.pop("merge_request_iid")
        note_id = args.pop("note_id")
        return await self._client.get(
            f"/projects/{project_id}/merge_requests/{mr_iid}/notes/{note_id}"
        )

    async def _handle_gitlab_create_merge_request_note(
        self, args: dict[str, Any]
    ) -> Any:
        """Create a new note (comment) for a merge request."""
        project_id = self._client.encode_path_param(args.pop("id"))
        mr_iid = args.pop("merge_request_iid")
        data = {k: v for k, v in args.items() if v is not None}
        return await self._client.post(
            f"/projects/{project_id}/merge_requests/{mr_iid}/notes",
            data=data,
        )

    async def _handle_gitlab_update_merge_request_note(
        self, args: dict[str, Any]
    ) -> Any:
        """Update an existing note (comment) for a merge request."""
        project_id = self._client.encode_path_param(args.pop("id"))
        mr_iid = args.pop("merge_request_iid")
        note_id = args.pop("note_id")
        data = {k: v for k, v in args.items() if v is not None}
        return await self._client.put(
            f"/projects/{project_id}/merge_requests/{mr_iid}/notes/{note_id}",
            data=data,
        )

    async def _handle_gitlab_delete_merge_request_note(
        self, args: dict[str, Any]
    ) -> Any:
        """Delete an existing note (comment) for a merge request."""
        project_id = self._client.encode_path_param(args.pop("id"))
        mr_iid = args.pop("merge_request_iid")
        note_id = args.pop("note_id")
        return await self._client.delete(
            f"/projects/{project_id}/merge_requests/{mr_iid}/notes/{note_id}"
        )

    # =========================================================================
    # Issue Handlers
    # =========================================================================

    async def _handle_gitlab_list_issues(self, args: dict[str, Any]) -> Any:
        """List issues."""
        project_id = self._client.encode_path_param(args.pop("id"))
        params = {k: v for k, v in args.items() if v is not None}
        return await self._client.get(
            f"/projects/{project_id}/issues",
            params=params,
        )

    async def _handle_gitlab_get_issue(self, args: dict[str, Any]) -> Any:
        """Get an issue."""
        project_id = self._client.encode_path_param(args["id"])
        issue_iid = args["issue_iid"]
        return await self._client.get(
            f"/projects/{project_id}/issues/{issue_iid}"
        )

    async def _handle_gitlab_create_issue(self, args: dict[str, Any]) -> Any:
        """Create an issue."""
        project_id = self._client.encode_path_param(args.pop("id"))
        return await self._client.post(
            f"/projects/{project_id}/issues",
            data=args,
        )

    async def _handle_gitlab_update_issue(self, args: dict[str, Any]) -> Any:
        """Update an issue."""
        project_id = self._client.encode_path_param(args.pop("id"))
        issue_iid = args.pop("issue_iid")
        data = {k: v for k, v in args.items() if v is not None}
        return await self._client.put(
            f"/projects/{project_id}/issues/{issue_iid}",
            data=data,
        )

    # =========================================================================
    # Pipeline Handlers
    # =========================================================================

    async def _handle_gitlab_list_pipelines(self, args: dict[str, Any]) -> Any:
        """List pipelines."""
        project_id = self._client.encode_path_param(args.pop("id"))
        params = {k: v for k, v in args.items() if v is not None}
        return await self._client.get(
            f"/projects/{project_id}/pipelines",
            params=params,
        )

    async def _handle_gitlab_get_pipeline(self, args: dict[str, Any]) -> Any:
        """Get a pipeline."""
        project_id = self._client.encode_path_param(args["id"])
        pipeline_id = args["pipeline_id"]
        return await self._client.get(
            f"/projects/{project_id}/pipelines/{pipeline_id}"
        )

    async def _handle_gitlab_create_pipeline(self, args: dict[str, Any]) -> Any:
        """Create a pipeline."""
        project_id = self._client.encode_path_param(args.pop("id"))
        return await self._client.post(
            f"/projects/{project_id}/pipeline",
            data=args,
        )

    async def _handle_gitlab_retry_pipeline(self, args: dict[str, Any]) -> Any:
        """Retry a pipeline."""
        project_id = self._client.encode_path_param(args["id"])
        pipeline_id = args["pipeline_id"]
        return await self._client.post(
            f"/projects/{project_id}/pipelines/{pipeline_id}/retry"
        )

    async def _handle_gitlab_cancel_pipeline(self, args: dict[str, Any]) -> Any:
        """Cancel a pipeline."""
        project_id = self._client.encode_path_param(args["id"])
        pipeline_id = args["pipeline_id"]
        return await self._client.post(
            f"/projects/{project_id}/pipelines/{pipeline_id}/cancel"
        )

    # =========================================================================
    # Job Handlers
    # =========================================================================

    async def _handle_gitlab_list_jobs(self, args: dict[str, Any]) -> Any:
        """List jobs."""
        project_id = self._client.encode_path_param(args.pop("id"))
        params = {k: v for k, v in args.items() if v is not None}
        return await self._client.get(
            f"/projects/{project_id}/jobs",
            params=params,
        )

    async def _handle_gitlab_get_job(self, args: dict[str, Any]) -> Any:
        """Get a job."""
        project_id = self._client.encode_path_param(args["id"])
        job_id = args["job_id"]
        return await self._client.get(
            f"/projects/{project_id}/jobs/{job_id}"
        )

    async def _handle_gitlab_retry_job(self, args: dict[str, Any]) -> Any:
        """Retry a job."""
        project_id = self._client.encode_path_param(args["id"])
        job_id = args["job_id"]
        return await self._client.post(
            f"/projects/{project_id}/jobs/{job_id}/retry"
        )

    async def _handle_gitlab_play_job(self, args: dict[str, Any]) -> Any:
        """Trigger a manual job."""
        project_id = self._client.encode_path_param(args["id"])
        job_id = args["job_id"]
        return await self._client.post(
            f"/projects/{project_id}/jobs/{job_id}/play"
        )

    # =========================================================================
    # Repository File Handlers
    # =========================================================================

    async def _handle_gitlab_get_file(self, args: dict[str, Any]) -> Any:
        """Get file content."""
        project_id = self._client.encode_path_param(args["id"])
        file_path = self._client.encode_path_param(args["file_path"])
        ref = args.get("ref", "main")

        result = await self._client.get(
            f"/projects/{project_id}/repository/files/{file_path}",
            params={"ref": ref},
        )

        # Decode content if base64 encoded
        if result.get("encoding") == "base64" and "content" in result:
            try:
                result["content_decoded"] = base64.b64decode(
                    result["content"]
                ).decode("utf-8")
            except Exception:
                pass  # Keep original content if decoding fails

        return result

    async def _handle_gitlab_create_file(self, args: dict[str, Any]) -> Any:
        """Create a file."""
        project_id = self._client.encode_path_param(args.pop("id"))
        file_path = self._client.encode_path_param(args.pop("file_path"))
        return await self._client.post(
            f"/projects/{project_id}/repository/files/{file_path}",
            data=args,
        )

    async def _handle_gitlab_update_file(self, args: dict[str, Any]) -> Any:
        """Update a file."""
        project_id = self._client.encode_path_param(args.pop("id"))
        file_path = self._client.encode_path_param(args.pop("file_path"))
        return await self._client.put(
            f"/projects/{project_id}/repository/files/{file_path}",
            data=args,
        )

    async def _handle_gitlab_delete_file(self, args: dict[str, Any]) -> Any:
        """Delete a file."""
        project_id = self._client.encode_path_param(args.pop("id"))
        file_path = self._client.encode_path_param(args.pop("file_path"))
        return await self._client.delete(
            f"/projects/{project_id}/repository/files/{file_path}",
            params=args,
        )

    # =========================================================================
    # Group Handlers
    # =========================================================================

    async def _handle_gitlab_list_groups(self, args: dict[str, Any]) -> Any:
        """List groups."""
        params = {k: v for k, v in args.items() if v is not None}
        return await self._client.get("/groups", params=params)

    async def _handle_gitlab_get_group(self, args: dict[str, Any]) -> Any:
        """Get a group."""
        group_id = self._client.encode_path_param(args["id"])
        return await self._client.get(f"/groups/{group_id}")

    # =========================================================================
    # User Handlers
    # =========================================================================

    async def _handle_gitlab_get_current_user(self, args: dict[str, Any]) -> Any:
        """Get current user."""
        return await self._client.get("/user")

    async def _handle_gitlab_list_users(self, args: dict[str, Any]) -> Any:
        """List users."""
        params = {k: v for k, v in args.items() if v is not None}
        return await self._client.get("/users", params=params)

    # =========================================================================
    # CI/CD Variable Handlers
    # =========================================================================

    async def _handle_gitlab_list_project_variables(self, args: dict[str, Any]) -> Any:
        """List project variables."""
        project_id = self._client.encode_path_param(args.pop("id"))
        params = {k: v for k, v in args.items() if v is not None}
        return await self._client.get(
            f"/projects/{project_id}/variables",
            params=params,
        )

    async def _handle_gitlab_create_project_variable(self, args: dict[str, Any]) -> Any:
        """Create a project variable."""
        project_id = self._client.encode_path_param(args.pop("id"))
        return await self._client.post(
            f"/projects/{project_id}/variables",
            data=args,
        )

    # =========================================================================
    # Metadata Handlers
    # =========================================================================

    async def _handle_gitlab_get_version(self, args: dict[str, Any]) -> Any:
        """Get GitLab version."""
        return await self._client.get("/version")

    async def _handle_gitlab_get_metadata(self, args: dict[str, Any]) -> Any:
        """Get GitLab metadata."""
        return await self._client.get("/metadata")
