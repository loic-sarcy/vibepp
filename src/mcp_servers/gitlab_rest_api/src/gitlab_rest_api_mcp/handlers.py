"""Tool handlers that execute GitLab API calls using python-gitlab."""

from __future__ import annotations

import base64
import logging
from typing import Any

from gitlab.exceptions import GitlabError

from .client import GitLabClient, GitLabClientError

logger = logging.getLogger(__name__)


class ToolHandler:
    """Handler for executing GitLab API tools via python-gitlab."""

    def __init__(self, client: GitLabClient) -> None:
        """Initialize the tool handler."""
        self._client = client
        self._gl = client.gitlab

    async def execute(self, tool_name: str, arguments: dict[str, Any]) -> Any:
        """Execute a tool by name."""
        handler = getattr(self, f"_handle_{tool_name}", None)
        if handler is None:
            raise ValueError(f"Unknown tool: {tool_name}")
        try:
            return await handler(arguments)
        except GitlabError as e:
            raise GitLabClientError(
                message=str(e),
                status_code=getattr(e, "response_code", None),
            ) from e

    def _serialize(self, obj: Any) -> Any:
        return self._client.serialize_object(obj)

    def _serialize_list(self, items: list) -> list:
        return self._client.serialize_list(items)

    def _filter_params(self, args: dict, keys: list[str]) -> dict:
        return {k: args[k] for k in keys if k in args and args[k] is not None}

    # =========================================================================
    # Project Handlers
    # =========================================================================

    async def _handle_gitlab_list_projects(self, args: dict) -> Any:
        params = self._filter_params(args, ["search", "owned", "membership", "visibility",
                                             "archived", "order_by", "sort", "per_page", "page"])
        projects = self._gl.projects.list(**params)
        return self._serialize_list(projects)

    async def _handle_gitlab_get_project(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        return self._serialize(project)

    async def _handle_gitlab_create_project(self, args: dict) -> Any:
        data = self._filter_params(args, ["name", "path", "namespace_id", "description",
                                           "visibility", "initialize_with_readme"])
        project = self._gl.projects.create(data)
        return self._serialize(project)

    async def _handle_gitlab_update_project(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        for key in ["name", "description", "visibility", "default_branch"]:
            if key in args and args[key] is not None:
                setattr(project, key, args[key])
        project.save()
        return self._serialize(project)

    async def _handle_gitlab_delete_project(self, args: dict) -> Any:
        self._gl.projects.delete(args["id"])
        return {"status": "deleted", "id": args["id"]}

    async def _handle_gitlab_fork_project(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = {}
        if "namespace" in args:
            data["namespace"] = args["namespace"]
        fork = project.forks.create(data)
        return self._serialize(fork)

    async def _handle_gitlab_star_project(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.star()
        return {"status": "starred", "id": args["id"]}

    async def _handle_gitlab_unstar_project(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.unstar()
        return {"status": "unstarred", "id": args["id"]}

    async def _handle_gitlab_archive_project(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.archive()
        return {"status": "archived", "id": args["id"]}

    async def _handle_gitlab_unarchive_project(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.unarchive()
        return {"status": "unarchived", "id": args["id"]}

    # =========================================================================
    # Group Handlers
    # =========================================================================

    async def _handle_gitlab_list_groups(self, args: dict) -> Any:
        params = self._filter_params(args, ["search", "owned", "order_by", "sort", "per_page", "page"])
        groups = self._gl.groups.list(**params)
        return self._serialize_list(groups)

    async def _handle_gitlab_get_group(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        return self._serialize(group)

    async def _handle_gitlab_create_group(self, args: dict) -> Any:
        data = self._filter_params(args, ["name", "path", "description", "visibility", "parent_id"])
        group = self._gl.groups.create(data)
        return self._serialize(group)

    async def _handle_gitlab_update_group(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        for key in ["name", "description", "visibility"]:
            if key in args and args[key] is not None:
                setattr(group, key, args[key])
        group.save()
        return self._serialize(group)

    async def _handle_gitlab_delete_group(self, args: dict) -> Any:
        self._gl.groups.delete(args["id"])
        return {"status": "deleted", "id": args["id"]}

    async def _handle_gitlab_list_group_members(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        params = self._filter_params(args, ["query", "per_page"])
        members = group.members.list(**params)
        return self._serialize_list(members)

    async def _handle_gitlab_add_group_member(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        member = group.members.create({"user_id": args["user_id"], "access_level": args["access_level"]})
        return self._serialize(member)

    # =========================================================================
    # Merge Request Handlers
    # =========================================================================

    async def _handle_gitlab_list_merge_requests(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = self._filter_params(args, ["state", "order_by", "sort", "per_page"])
        mrs = project.mergerequests.list(**params)
        return self._serialize_list(mrs)

    async def _handle_gitlab_get_merge_request(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        return self._serialize(mr)

    async def _handle_gitlab_create_merge_request(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = self._filter_params(args, ["source_branch", "target_branch", "title",
                                           "description", "assignee_id", "labels"])
        mr = project.mergerequests.create(data)
        return self._serialize(mr)

    async def _handle_gitlab_update_merge_request(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        for key in ["title", "description", "state_event", "labels"]:
            if key in args and args[key] is not None:
                setattr(mr, key, args[key])
        mr.save()
        return self._serialize(mr)

    async def _handle_gitlab_accept_merge_request(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        kwargs = self._filter_params(args, ["merge_commit_message", "squash", "should_remove_source_branch"])
        mr.merge(**kwargs)
        return self._serialize(mr)

    async def _handle_gitlab_merge_request_changes(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        return mr.changes()

    async def _handle_gitlab_merge_request_commits(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        return mr.commits()

    async def _handle_gitlab_approve_merge_request(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        mr.approve()
        return {"status": "approved", "mr_iid": args["mr_iid"]}

    async def _handle_gitlab_list_merge_request_notes(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        params = self._filter_params(args, ["per_page"])
        notes = mr.notes.list(**params)
        return self._serialize_list(notes)

    async def _handle_gitlab_create_merge_request_note(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        note = mr.notes.create({"body": args["body"]})
        return self._serialize(note)

    async def _handle_gitlab_update_merge_request_note(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        note = mr.notes.get(args["note_id"])
        note.body = args["body"]
        note.save()
        return self._serialize(note)

    async def _handle_gitlab_delete_merge_request_note(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        mr.notes.delete(args["note_id"])
        return {"status": "deleted", "note_id": args["note_id"]}

    # =========================================================================
    # Issue Handlers
    # =========================================================================

    async def _handle_gitlab_list_issues(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = self._filter_params(args, ["state", "labels", "milestone", "order_by", "per_page"])
        issues = project.issues.list(**params)
        return self._serialize_list(issues)

    async def _handle_gitlab_get_issue(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        issue = project.issues.get(args["issue_iid"])
        return self._serialize(issue)

    async def _handle_gitlab_create_issue(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = self._filter_params(args, ["title", "description", "assignee_ids", "labels", "milestone_id"])
        issue = project.issues.create(data)
        return self._serialize(issue)

    async def _handle_gitlab_update_issue(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        issue = project.issues.get(args["issue_iid"])
        for key in ["title", "description", "state_event", "labels"]:
            if key in args and args[key] is not None:
                setattr(issue, key, args[key])
        issue.save()
        return self._serialize(issue)

    async def _handle_gitlab_delete_issue(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.issues.delete(args["issue_iid"])
        return {"status": "deleted", "issue_iid": args["issue_iid"]}

    async def _handle_gitlab_list_issue_notes(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        issue = project.issues.get(args["issue_iid"])
        params = self._filter_params(args, ["per_page"])
        notes = issue.notes.list(**params)
        return self._serialize_list(notes)

    async def _handle_gitlab_create_issue_note(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        issue = project.issues.get(args["issue_iid"])
        note = issue.notes.create({"body": args["body"]})
        return self._serialize(note)

    # =========================================================================
    # Pipeline Handlers
    # =========================================================================

    async def _handle_gitlab_list_pipelines(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = self._filter_params(args, ["status", "ref", "per_page"])
        pipelines = project.pipelines.list(**params)
        return self._serialize_list(pipelines)

    async def _handle_gitlab_get_pipeline(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        pipeline = project.pipelines.get(args["pipeline_id"])
        return self._serialize(pipeline)

    async def _handle_gitlab_create_pipeline(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = {"ref": args["ref"]}
        if "variables" in args:
            data["variables"] = args["variables"]
        pipeline = project.pipelines.create(data)
        return self._serialize(pipeline)

    async def _handle_gitlab_retry_pipeline(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        pipeline = project.pipelines.get(args["pipeline_id"])
        pipeline.retry()
        return {"status": "retried", "pipeline_id": args["pipeline_id"]}

    async def _handle_gitlab_cancel_pipeline(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        pipeline = project.pipelines.get(args["pipeline_id"])
        pipeline.cancel()
        return {"status": "canceled", "pipeline_id": args["pipeline_id"]}

    async def _handle_gitlab_delete_pipeline(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.pipelines.delete(args["pipeline_id"])
        return {"status": "deleted", "pipeline_id": args["pipeline_id"]}

    # =========================================================================
    # Job Handlers
    # =========================================================================

    async def _handle_gitlab_list_jobs(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = self._filter_params(args, ["scope", "per_page"])
        jobs = project.jobs.list(**params)
        return self._serialize_list(jobs)

    async def _handle_gitlab_list_pipeline_jobs(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        pipeline = project.pipelines.get(args["pipeline_id"])
        jobs = pipeline.jobs.list()
        return self._serialize_list(jobs)

    async def _handle_gitlab_get_job(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        job = project.jobs.get(args["job_id"])
        return self._serialize(job)

    async def _handle_gitlab_retry_job(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        job = project.jobs.get(args["job_id"])
        job.retry()
        return {"status": "retried", "job_id": args["job_id"]}

    async def _handle_gitlab_cancel_job(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        job = project.jobs.get(args["job_id"])
        job.cancel()
        return {"status": "canceled", "job_id": args["job_id"]}

    async def _handle_gitlab_get_job_trace(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        job = project.jobs.get(args["job_id"])
        trace = job.trace()
        return {"job_id": args["job_id"], "trace": trace.decode("utf-8") if isinstance(trace, bytes) else trace}

    # =========================================================================
    # Branch Handlers
    # =========================================================================

    async def _handle_gitlab_list_branches(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = self._filter_params(args, ["search", "per_page"])
        branches = project.branches.list(**params)
        return self._serialize_list(branches)

    async def _handle_gitlab_get_branch(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        branch = project.branches.get(args["branch"])
        return self._serialize(branch)

    async def _handle_gitlab_create_branch(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        branch = project.branches.create({"branch": args["branch"], "ref": args["ref"]})
        return self._serialize(branch)

    async def _handle_gitlab_delete_branch(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.branches.delete(args["branch"])
        return {"status": "deleted", "branch": args["branch"]}

    # =========================================================================
    # Commit Handlers
    # =========================================================================

    async def _handle_gitlab_list_commits(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = self._filter_params(args, ["ref_name", "since", "until", "per_page"])
        commits = project.commits.list(**params)
        return self._serialize_list(commits)

    async def _handle_gitlab_get_commit(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        commit = project.commits.get(args["sha"])
        return self._serialize(commit)

    async def _handle_gitlab_get_commit_diff(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        commit = project.commits.get(args["sha"])
        return commit.diff()

    async def _handle_gitlab_create_commit(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = {
            "branch": args["branch"],
            "commit_message": args["commit_message"],
            "actions": args["actions"],
        }
        commit = project.commits.create(data)
        return self._serialize(commit)

    # =========================================================================
    # File Handlers
    # =========================================================================

    async def _handle_gitlab_get_file(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        ref = args.get("ref", "main")
        f = project.files.get(file_path=args["file_path"], ref=ref)
        return {
            "file_path": f.file_path,
            "file_name": f.file_name,
            "size": f.size,
            "encoding": f.encoding,
            "content": f.decode().decode("utf-8") if isinstance(f.decode(), bytes) else f.decode(),
            "ref": ref,
        }

    async def _handle_gitlab_create_file(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        f = project.files.create({
            "file_path": args["file_path"],
            "branch": args["branch"],
            "content": args["content"],
            "commit_message": args["commit_message"],
        })
        return self._serialize(f)

    async def _handle_gitlab_update_file(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        f = project.files.get(file_path=args["file_path"], ref=args["branch"])
        f.content = args["content"]
        f.save(branch=args["branch"], commit_message=args["commit_message"])
        return {"status": "updated", "file_path": args["file_path"]}

    async def _handle_gitlab_delete_file(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.files.delete(
            file_path=args["file_path"],
            branch=args["branch"],
            commit_message=args["commit_message"],
        )
        return {"status": "deleted", "file_path": args["file_path"]}

    async def _handle_gitlab_list_repository_tree(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = self._filter_params(args, ["path", "ref", "recursive"])
        tree = project.repository_tree(**params)
        return tree

    # =========================================================================
    # User Handlers
    # =========================================================================

    async def _handle_gitlab_list_users(self, args: dict) -> Any:
        params = self._filter_params(args, ["search", "username", "active", "per_page"])
        users = self._gl.users.list(**params)
        return self._serialize_list(users)

    async def _handle_gitlab_get_user(self, args: dict) -> Any:
        user = self._gl.users.get(args["user_id"])
        return self._serialize(user)

    async def _handle_gitlab_get_current_user(self, args: dict) -> Any:
        self._gl.auth()
        return self._serialize(self._gl.user)

    # =========================================================================
    # Variable Handlers
    # =========================================================================

    async def _handle_gitlab_list_project_variables(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        variables = project.variables.list()
        return self._serialize_list(variables)

    async def _handle_gitlab_get_project_variable(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        var = project.variables.get(args["key"])
        return self._serialize(var)

    async def _handle_gitlab_create_project_variable(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = self._filter_params(args, ["key", "value", "protected", "masked"])
        var = project.variables.create(data)
        return self._serialize(var)

    async def _handle_gitlab_delete_project_variable(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.variables.delete(args["key"])
        return {"status": "deleted", "key": args["key"]}

    # =========================================================================
    # Runner Handlers
    # =========================================================================

    async def _handle_gitlab_list_runners(self, args: dict) -> Any:
        params = self._filter_params(args, ["scope", "type", "per_page"])
        runners = self._gl.runners.list(**params)
        return self._serialize_list(runners)

    async def _handle_gitlab_get_runner(self, args: dict) -> Any:
        runner = self._gl.runners.get(args["runner_id"])
        return self._serialize(runner)

    async def _handle_gitlab_list_project_runners(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        runners = project.runners.list()
        return self._serialize_list(runners)

    # =========================================================================
    # Hook Handlers
    # =========================================================================

    async def _handle_gitlab_list_project_hooks(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        hooks = project.hooks.list()
        return self._serialize_list(hooks)

    async def _handle_gitlab_create_project_hook(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = self._filter_params(args, ["url", "push_events", "merge_requests_events",
                                           "issues_events", "pipeline_events"])
        hook = project.hooks.create(data)
        return self._serialize(hook)

    async def _handle_gitlab_delete_project_hook(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.hooks.delete(args["hook_id"])
        return {"status": "deleted", "hook_id": args["hook_id"]}

    # =========================================================================
    # Label Handlers
    # =========================================================================

    async def _handle_gitlab_list_project_labels(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        labels = project.labels.list()
        return self._serialize_list(labels)

    async def _handle_gitlab_create_project_label(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = self._filter_params(args, ["name", "color", "description"])
        label = project.labels.create(data)
        return self._serialize(label)

    # =========================================================================
    # Milestone Handlers
    # =========================================================================

    async def _handle_gitlab_list_milestones(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = self._filter_params(args, ["state"])
        milestones = project.milestones.list(**params)
        return self._serialize_list(milestones)

    async def _handle_gitlab_create_milestone(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = self._filter_params(args, ["title", "description", "due_date", "start_date"])
        milestone = project.milestones.create(data)
        return self._serialize(milestone)

    # =========================================================================
    # Tag Handlers
    # =========================================================================

    async def _handle_gitlab_list_tags(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = self._filter_params(args, ["search"])
        tags = project.tags.list(**params)
        return self._serialize_list(tags)

    async def _handle_gitlab_create_tag(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = self._filter_params(args, ["tag_name", "ref", "message"])
        tag = project.tags.create(data)
        return self._serialize(tag)

    async def _handle_gitlab_delete_tag(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.tags.delete(args["tag_name"])
        return {"status": "deleted", "tag_name": args["tag_name"]}

    # =========================================================================
    # Release Handlers
    # =========================================================================

    async def _handle_gitlab_list_releases(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        releases = project.releases.list()
        return self._serialize_list(releases)

    async def _handle_gitlab_create_release(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = self._filter_params(args, ["tag_name", "name", "description"])
        release = project.releases.create(data)
        return self._serialize(release)

    async def _handle_gitlab_get_release(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        release = project.releases.get(args["tag_name"])
        return self._serialize(release)

    async def _handle_gitlab_update_release(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        release = project.releases.get(args["tag_name"])
        for key in ["name", "description"]:
            if key in args and args[key] is not None:
                setattr(release, key, args[key])
        release.save()
        return self._serialize(release)

    async def _handle_gitlab_delete_release(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.releases.delete(args["tag_name"])
        return {"status": "deleted", "tag_name": args["tag_name"]}

    # =========================================================================
    # MR Approvals Handlers
    # =========================================================================

    async def _handle_gitlab_get_merge_request_approvals(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        approvals = mr.approvals.get()
        return self._serialize(approvals)

    async def _handle_gitlab_get_merge_request_approval_rules(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        rules = mr.approval_rules.list()
        return self._serialize_list(rules)

    async def _handle_gitlab_unapprove_merge_request(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        mr.unapprove()
        return {"status": "unapproved", "mr_iid": args["mr_iid"]}

    async def _handle_gitlab_rebase_merge_request(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        mr.rebase()
        return {"status": "rebase_started", "mr_iid": args["mr_iid"]}

    # =========================================================================
    # MR Discussions Handlers
    # =========================================================================

    async def _handle_gitlab_list_merge_request_discussions(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        params = self._filter_params(args, ["per_page"])
        discussions = mr.discussions.list(**params)
        return self._serialize_list(discussions)

    async def _handle_gitlab_create_merge_request_discussion(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        data = {"body": args["body"]}
        if "position" in args:
            data["position"] = args["position"]
        discussion = mr.discussions.create(data)
        return self._serialize(discussion)

    async def _handle_gitlab_resolve_merge_request_discussion(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        discussion = mr.discussions.get(args["discussion_id"])
        discussion.resolved = args["resolved"]
        discussion.save()
        return self._serialize(discussion)

    async def _handle_gitlab_add_merge_request_discussion_note(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        discussion = mr.discussions.get(args["discussion_id"])
        note = discussion.notes.create({"body": args["body"]})
        return self._serialize(note)

    # =========================================================================
    # Issue Discussions Handlers
    # =========================================================================

    async def _handle_gitlab_list_issue_discussions(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        issue = project.issues.get(args["issue_iid"])
        params = self._filter_params(args, ["per_page"])
        discussions = issue.discussions.list(**params)
        return self._serialize_list(discussions)

    async def _handle_gitlab_create_issue_discussion(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        issue = project.issues.get(args["issue_iid"])
        discussion = issue.discussions.create({"body": args["body"]})
        return self._serialize(discussion)

    # =========================================================================
    # Protected Branches Handlers
    # =========================================================================

    async def _handle_gitlab_list_protected_branches(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        branches = project.protectedbranches.list()
        return self._serialize_list(branches)

    async def _handle_gitlab_get_protected_branch(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        branch = project.protectedbranches.get(args["name"])
        return self._serialize(branch)

    async def _handle_gitlab_protect_branch(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = self._filter_params(args, ["name", "push_access_level", "merge_access_level", "allow_force_push"])
        branch = project.protectedbranches.create(data)
        return self._serialize(branch)

    async def _handle_gitlab_unprotect_branch(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.protectedbranches.delete(args["name"])
        return {"status": "unprotected", "name": args["name"]}

    # =========================================================================
    # Protected Tags Handlers
    # =========================================================================

    async def _handle_gitlab_list_protected_tags(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        tags = project.protectedtags.list()
        return self._serialize_list(tags)

    async def _handle_gitlab_protect_tag(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = self._filter_params(args, ["name", "create_access_level"])
        tag = project.protectedtags.create(data)
        return self._serialize(tag)

    async def _handle_gitlab_unprotect_tag(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.protectedtags.delete(args["name"])
        return {"status": "unprotected", "name": args["name"]}

    # =========================================================================
    # Deploy Keys Handlers
    # =========================================================================

    async def _handle_gitlab_list_deploy_keys(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        keys = project.keys.list()
        return self._serialize_list(keys)

    async def _handle_gitlab_get_deploy_key(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        key = project.keys.get(args["key_id"])
        return self._serialize(key)

    async def _handle_gitlab_create_deploy_key(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = self._filter_params(args, ["title", "key", "can_push"])
        key = project.keys.create(data)
        return self._serialize(key)

    async def _handle_gitlab_delete_deploy_key(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.keys.delete(args["key_id"])
        return {"status": "deleted", "key_id": args["key_id"]}

    # =========================================================================
    # Deploy Tokens Handlers
    # =========================================================================

    async def _handle_gitlab_list_project_deploy_tokens(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        tokens = project.deploytokens.list()
        return self._serialize_list(tokens)

    async def _handle_gitlab_create_project_deploy_token(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = self._filter_params(args, ["name", "scopes", "expires_at", "username"])
        token = project.deploytokens.create(data)
        return self._serialize(token)

    async def _handle_gitlab_delete_project_deploy_token(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.deploytokens.delete(args["token_id"])
        return {"status": "deleted", "token_id": args["token_id"]}

    # =========================================================================
    # Environments Handlers
    # =========================================================================

    async def _handle_gitlab_list_environments(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = self._filter_params(args, ["name", "states", "per_page"])
        envs = project.environments.list(**params)
        return self._serialize_list(envs)

    async def _handle_gitlab_get_environment(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        env = project.environments.get(args["environment_id"])
        return self._serialize(env)

    async def _handle_gitlab_create_environment(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = self._filter_params(args, ["name", "external_url"])
        env = project.environments.create(data)
        return self._serialize(env)

    async def _handle_gitlab_update_environment(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        env = project.environments.get(args["environment_id"])
        for key in ["name", "external_url"]:
            if key in args and args[key] is not None:
                setattr(env, key, args[key])
        env.save()
        return self._serialize(env)

    async def _handle_gitlab_delete_environment(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.environments.delete(args["environment_id"])
        return {"status": "deleted", "environment_id": args["environment_id"]}

    async def _handle_gitlab_stop_environment(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        env = project.environments.get(args["environment_id"])
        env.stop()
        return {"status": "stopped", "environment_id": args["environment_id"]}

    # =========================================================================
    # Deployments Handlers
    # =========================================================================

    async def _handle_gitlab_list_deployments(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = self._filter_params(args, ["environment", "status", "per_page"])
        deployments = project.deployments.list(**params)
        return self._serialize_list(deployments)

    async def _handle_gitlab_get_deployment(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        deployment = project.deployments.get(args["deployment_id"])
        return self._serialize(deployment)

    # =========================================================================
    # Project Members Handlers
    # =========================================================================

    async def _handle_gitlab_list_project_members(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = self._filter_params(args, ["query", "per_page"])
        members = project.members.list(**params)
        return self._serialize_list(members)

    async def _handle_gitlab_get_project_member(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        member = project.members.get(args["user_id"])
        return self._serialize(member)

    async def _handle_gitlab_add_project_member(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = self._filter_params(args, ["user_id", "access_level", "expires_at"])
        member = project.members.create(data)
        return self._serialize(member)

    async def _handle_gitlab_update_project_member(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        member = project.members.get(args["user_id"])
        for key in ["access_level", "expires_at"]:
            if key in args and args[key] is not None:
                setattr(member, key, args[key])
        member.save()
        return self._serialize(member)

    async def _handle_gitlab_remove_project_member(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.members.delete(args["user_id"])
        return {"status": "removed", "user_id": args["user_id"]}

    # =========================================================================
    # Project Access Tokens Handlers
    # =========================================================================

    async def _handle_gitlab_list_project_access_tokens(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        tokens = project.access_tokens.list()
        return self._serialize_list(tokens)

    async def _handle_gitlab_create_project_access_token(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = self._filter_params(args, ["name", "scopes", "access_level", "expires_at"])
        token = project.access_tokens.create(data)
        return self._serialize(token)

    async def _handle_gitlab_revoke_project_access_token(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.access_tokens.delete(args["token_id"])
        return {"status": "revoked", "token_id": args["token_id"]}

    # =========================================================================
    # Repository Compare Handlers
    # =========================================================================

    async def _handle_gitlab_compare_repository(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = {"from": args["from_"], "to": args["to"]}
        if "straight" in args:
            params["straight"] = args["straight"]
        result = project.repository_compare(**params)
        return result

    async def _handle_gitlab_get_repository_contributors(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = self._filter_params(args, ["per_page"])
        contributors = project.repository_contributors(**params)
        return contributors

    # =========================================================================
    # MR Diffs Handlers
    # =========================================================================

    async def _handle_gitlab_list_merge_request_diffs(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        diffs = mr.diffs.list()
        return self._serialize_list(diffs)

    async def _handle_gitlab_get_merge_request_diff(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        diff = mr.diffs.get(args["version_id"])
        return self._serialize(diff)

    # =========================================================================
    # Award Emoji Handlers
    # =========================================================================

    async def _handle_gitlab_list_merge_request_award_emojis(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        emojis = mr.awardemojis.list()
        return self._serialize_list(emojis)

    async def _handle_gitlab_create_merge_request_award_emoji(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        emoji = mr.awardemojis.create({"name": args["name"]})
        return self._serialize(emoji)

    async def _handle_gitlab_delete_merge_request_award_emoji(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        mr.awardemojis.delete(args["award_id"])
        return {"status": "deleted", "award_id": args["award_id"]}

    async def _handle_gitlab_list_issue_award_emojis(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        issue = project.issues.get(args["issue_iid"])
        emojis = issue.awardemojis.list()
        return self._serialize_list(emojis)

    async def _handle_gitlab_create_issue_award_emoji(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        issue = project.issues.get(args["issue_iid"])
        emoji = issue.awardemojis.create({"name": args["name"]})
        return self._serialize(emoji)

    # =========================================================================
    # Time Tracking Handlers
    # =========================================================================

    async def _handle_gitlab_get_issue_time_stats(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        issue = project.issues.get(args["issue_iid"])
        return issue.time_stats()

    async def _handle_gitlab_set_issue_time_estimate(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        issue = project.issues.get(args["issue_iid"])
        issue.time_estimate(args["duration"])
        return {"status": "estimate_set", "duration": args["duration"]}

    async def _handle_gitlab_add_issue_time_spent(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        issue = project.issues.get(args["issue_iid"])
        kwargs = {"duration": args["duration"]}
        if "summary" in args:
            kwargs["summary"] = args["summary"]
        issue.add_spent_time(**kwargs)
        return {"status": "time_added", "duration": args["duration"]}

    async def _handle_gitlab_reset_issue_time_spent(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        issue = project.issues.get(args["issue_iid"])
        issue.reset_spent_time()
        return {"status": "time_reset", "issue_iid": args["issue_iid"]}

    async def _handle_gitlab_get_merge_request_time_stats(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        return mr.time_stats()

    async def _handle_gitlab_add_merge_request_time_spent(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        mr.add_spent_time(args["duration"])
        return {"status": "time_added", "duration": args["duration"]}

    # =========================================================================
    # Todos Handlers
    # =========================================================================

    async def _handle_gitlab_list_todos(self, args: dict) -> Any:
        params = self._filter_params(args, ["action", "state", "type", "per_page"])
        todos = self._gl.todos.list(**params)
        return self._serialize_list(todos)

    async def _handle_gitlab_mark_todo_done(self, args: dict) -> Any:
        todo = self._gl.todos.get(args["todo_id"])
        todo.mark_as_done()
        return {"status": "done", "todo_id": args["todo_id"]}

    async def _handle_gitlab_mark_all_todos_done(self, args: dict) -> Any:
        self._gl.todos.mark_all_as_done()
        return {"status": "all_done"}

    async def _handle_gitlab_create_issue_todo(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        issue = project.issues.get(args["issue_iid"])
        todo = issue.todo()
        return self._serialize(todo)

    async def _handle_gitlab_create_merge_request_todo(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        todo = mr.todo()
        return self._serialize(todo)

    # =========================================================================
    # Search Handlers
    # =========================================================================

    async def _handle_gitlab_search_global(self, args: dict) -> Any:
        params = self._filter_params(args, ["scope", "search", "per_page"])
        results = self._gl.search(params["scope"], params["search"])
        return list(results)

    async def _handle_gitlab_search_project(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = self._filter_params(args, ["per_page"])
        results = project.search(args["scope"], args["search"], **params)
        return list(results)

    async def _handle_gitlab_search_group(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        params = self._filter_params(args, ["per_page"])
        results = group.search(args["scope"], args["search"], **params)
        return list(results)

    # =========================================================================
    # Namespace Handlers
    # =========================================================================

    async def _handle_gitlab_list_namespaces(self, args: dict) -> Any:
        params = self._filter_params(args, ["search", "per_page"])
        namespaces = self._gl.namespaces.list(**params)
        return self._serialize_list(namespaces)

    async def _handle_gitlab_get_namespace(self, args: dict) -> Any:
        namespace = self._gl.namespaces.get(args["namespace_id"])
        return self._serialize(namespace)

    # =========================================================================
    # Events Handlers
    # =========================================================================

    async def _handle_gitlab_list_project_events(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = self._filter_params(args, ["action", "target_type", "per_page"])
        events = project.events.list(**params)
        return self._serialize_list(events)

    async def _handle_gitlab_list_user_events(self, args: dict) -> Any:
        user = self._gl.users.get(args["user_id"])
        params = self._filter_params(args, ["action", "per_page"])
        events = user.events.list(**params)
        return self._serialize_list(events)

    # =========================================================================
    # Snippets Handlers
    # =========================================================================

    async def _handle_gitlab_list_project_snippets(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = self._filter_params(args, ["per_page"])
        snippets = project.snippets.list(**params)
        return self._serialize_list(snippets)

    async def _handle_gitlab_get_project_snippet(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        snippet = project.snippets.get(args["snippet_id"])
        return self._serialize(snippet)

    async def _handle_gitlab_create_project_snippet(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = self._filter_params(args, ["title", "file_name", "content", "visibility", "description"])
        snippet = project.snippets.create(data)
        return self._serialize(snippet)

    async def _handle_gitlab_update_project_snippet(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        snippet = project.snippets.get(args["snippet_id"])
        for key in ["title", "file_name", "content", "visibility"]:
            if key in args and args[key] is not None:
                setattr(snippet, key, args[key])
        snippet.save()
        return self._serialize(snippet)

    async def _handle_gitlab_delete_project_snippet(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.snippets.delete(args["snippet_id"])
        return {"status": "deleted", "snippet_id": args["snippet_id"]}

    async def _handle_gitlab_get_snippet_content(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        snippet = project.snippets.get(args["snippet_id"])
        content = snippet.content()
        return {"snippet_id": args["snippet_id"], "content": content.decode("utf-8") if isinstance(content, bytes) else content}

    # =========================================================================
    # Wiki Handlers
    # =========================================================================

    async def _handle_gitlab_list_wiki_pages(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = self._filter_params(args, ["with_content"])
        pages = project.wikis.list(**params)
        return self._serialize_list(pages)

    async def _handle_gitlab_get_wiki_page(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        page = project.wikis.get(args["slug"])
        return self._serialize(page)

    async def _handle_gitlab_create_wiki_page(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = self._filter_params(args, ["title", "content", "format"])
        page = project.wikis.create(data)
        return self._serialize(page)

    async def _handle_gitlab_update_wiki_page(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        page = project.wikis.get(args["slug"])
        for key in ["title", "content", "format"]:
            if key in args and args[key] is not None:
                setattr(page, key, args[key])
        page.save()
        return self._serialize(page)

    async def _handle_gitlab_delete_wiki_page(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.wikis.delete(args["slug"])
        return {"status": "deleted", "slug": args["slug"]}

    # =========================================================================
    # Container Registry Handlers
    # =========================================================================

    async def _handle_gitlab_list_registry_repositories(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = self._filter_params(args, ["per_page"])
        repos = project.repositories.list(**params)
        return self._serialize_list(repos)

    async def _handle_gitlab_delete_registry_repository(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.repositories.delete(args["repository_id"])
        return {"status": "deleted", "repository_id": args["repository_id"]}

    async def _handle_gitlab_list_registry_tags(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        repo = project.repositories.get(args["repository_id"])
        tags = repo.tags.list()
        return self._serialize_list(tags)

    async def _handle_gitlab_get_registry_tag(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        repo = project.repositories.get(args["repository_id"])
        tag = repo.tags.get(args["tag_name"])
        return self._serialize(tag)

    async def _handle_gitlab_delete_registry_tag(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        repo = project.repositories.get(args["repository_id"])
        repo.tags.delete(args["tag_name"])
        return {"status": "deleted", "tag_name": args["tag_name"]}

    async def _handle_gitlab_delete_registry_tags_bulk(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        repo = project.repositories.get(args["repository_id"])
        params = self._filter_params(args, ["name_regex_delete", "name_regex_keep", "keep_n", "older_than"])
        repo.tags.delete_in_bulk(**params)
        return {"status": "bulk_delete_started", "repository_id": args["repository_id"]}

    # =========================================================================
    # Packages Handlers
    # =========================================================================

    async def _handle_gitlab_list_packages(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = self._filter_params(args, ["package_type", "package_name", "per_page"])
        packages = project.packages.list(**params)
        return self._serialize_list(packages)

    async def _handle_gitlab_get_package(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        package = project.packages.get(args["package_id"])
        return self._serialize(package)

    async def _handle_gitlab_delete_package(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.packages.delete(args["package_id"])
        return {"status": "deleted", "package_id": args["package_id"]}

    async def _handle_gitlab_list_package_files(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        package = project.packages.get(args["package_id"])
        files = package.package_files.list()
        return self._serialize_list(files)

    # =========================================================================
    # Pipeline Schedules Handlers
    # =========================================================================

    async def _handle_gitlab_list_pipeline_schedules(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        schedules = project.pipelineschedules.list()
        return self._serialize_list(schedules)

    async def _handle_gitlab_get_pipeline_schedule(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        schedule = project.pipelineschedules.get(args["schedule_id"])
        return self._serialize(schedule)

    async def _handle_gitlab_create_pipeline_schedule(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = self._filter_params(args, ["description", "ref", "cron", "cron_timezone", "active"])
        schedule = project.pipelineschedules.create(data)
        return self._serialize(schedule)

    async def _handle_gitlab_update_pipeline_schedule(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        schedule = project.pipelineschedules.get(args["schedule_id"])
        for key in ["description", "ref", "cron", "active"]:
            if key in args and args[key] is not None:
                setattr(schedule, key, args[key])
        schedule.save()
        return self._serialize(schedule)

    async def _handle_gitlab_delete_pipeline_schedule(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.pipelineschedules.delete(args["schedule_id"])
        return {"status": "deleted", "schedule_id": args["schedule_id"]}

    async def _handle_gitlab_run_pipeline_schedule(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        schedule = project.pipelineschedules.get(args["schedule_id"])
        schedule.play()
        return {"status": "triggered", "schedule_id": args["schedule_id"]}

    async def _handle_gitlab_list_pipeline_schedule_variables(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        schedule = project.pipelineschedules.get(args["schedule_id"])
        variables = schedule.variables.list()
        return self._serialize_list(variables)

    async def _handle_gitlab_create_pipeline_schedule_variable(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        schedule = project.pipelineschedules.get(args["schedule_id"])
        var = schedule.variables.create({"key": args["key"], "value": args["value"]})
        return self._serialize(var)

    # =========================================================================
    # Pipeline Triggers Handlers
    # =========================================================================

    async def _handle_gitlab_list_triggers(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        triggers = project.triggers.list()
        return self._serialize_list(triggers)

    async def _handle_gitlab_get_trigger(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        trigger = project.triggers.get(args["trigger_id"])
        return self._serialize(trigger)

    async def _handle_gitlab_create_trigger(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        trigger = project.triggers.create({"description": args["description"]})
        return self._serialize(trigger)

    async def _handle_gitlab_update_trigger(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        trigger = project.triggers.get(args["trigger_id"])
        trigger.description = args["description"]
        trigger.save()
        return self._serialize(trigger)

    async def _handle_gitlab_delete_trigger(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.triggers.delete(args["trigger_id"])
        return {"status": "deleted", "trigger_id": args["trigger_id"]}

    async def _handle_gitlab_run_trigger(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = {"ref": args["ref"], "token": args["token"]}
        if "variables" in args:
            data["variables"] = args["variables"]
        pipeline = project.trigger_pipeline(**data)
        return self._serialize(pipeline)

    # =========================================================================
    # Commit Operations Handlers
    # =========================================================================

    async def _handle_gitlab_cherry_pick_commit(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        commit = project.commits.get(args["sha"])
        result = commit.cherry_pick(args["branch"])
        return result

    async def _handle_gitlab_revert_commit(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        commit = project.commits.get(args["sha"])
        result = commit.revert(args["branch"])
        return result

    async def _handle_gitlab_list_commit_statuses(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        commit = project.commits.get(args["sha"])
        params = self._filter_params(args, ["ref", "stage", "name"])
        statuses = commit.statuses.list(**params)
        return self._serialize_list(statuses)

    async def _handle_gitlab_create_commit_status(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        commit = project.commits.get(args["sha"])
        data = self._filter_params(args, ["state", "ref", "name", "target_url", "description"])
        status = commit.statuses.create(data)
        return self._serialize(status)

    async def _handle_gitlab_get_commit_refs(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        commit = project.commits.get(args["sha"])
        params = self._filter_params(args, ["type"])
        refs = commit.refs(**params)
        return refs

    async def _handle_gitlab_get_commit_comments(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        commit = project.commits.get(args["sha"])
        comments = commit.comments.list()
        return self._serialize_list(comments)

    async def _handle_gitlab_create_commit_comment(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        commit = project.commits.get(args["sha"])
        data = self._filter_params(args, ["note", "path", "line", "line_type"])
        comment = commit.comments.create(data)
        return self._serialize(comment)

    # =========================================================================
    # Group Variables Handlers
    # =========================================================================

    async def _handle_gitlab_list_group_variables(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        variables = group.variables.list()
        return self._serialize_list(variables)

    async def _handle_gitlab_get_group_variable(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        var = group.variables.get(args["key"])
        return self._serialize(var)

    async def _handle_gitlab_create_group_variable(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        data = self._filter_params(args, ["key", "value", "protected", "masked", "environment_scope"])
        var = group.variables.create(data)
        return self._serialize(var)

    async def _handle_gitlab_update_group_variable(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        var = group.variables.get(args["key"])
        for key in ["value", "protected", "masked"]:
            if key in args and args[key] is not None:
                setattr(var, key, args[key])
        var.save()
        return self._serialize(var)

    async def _handle_gitlab_delete_group_variable(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        group.variables.delete(args["key"])
        return {"status": "deleted", "key": args["key"]}

    # =========================================================================
    # Badges Handlers
    # =========================================================================

    async def _handle_gitlab_list_project_badges(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        badges = project.badges.list()
        return self._serialize_list(badges)

    async def _handle_gitlab_create_project_badge(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = self._filter_params(args, ["link_url", "image_url", "name"])
        badge = project.badges.create(data)
        return self._serialize(badge)

    async def _handle_gitlab_delete_project_badge(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.badges.delete(args["badge_id"])
        return {"status": "deleted", "badge_id": args["badge_id"]}

    # =========================================================================
    # Issue Links Handlers
    # =========================================================================

    async def _handle_gitlab_list_issue_links(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        issue = project.issues.get(args["issue_iid"])
        links = issue.links.list()
        return self._serialize_list(links)

    async def _handle_gitlab_create_issue_link(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        issue = project.issues.get(args["issue_iid"])
        data = {
            "target_project_id": args["target_project_id"],
            "target_issue_iid": args["target_issue_iid"],
        }
        if "link_type" in args:
            data["link_type"] = args["link_type"]
        link = issue.links.create(data)
        return self._serialize(link)

    async def _handle_gitlab_delete_issue_link(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        issue = project.issues.get(args["issue_iid"])
        issue.links.delete(args["issue_link_id"])
        return {"status": "deleted", "issue_link_id": args["issue_link_id"]}

    # =========================================================================
    # MR Related Issues Handler
    # =========================================================================

    async def _handle_gitlab_list_merge_request_related_issues(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        issues = mr.closes_issues()
        return issues

    # =========================================================================
    # Project Import/Export Handlers
    # =========================================================================

    async def _handle_gitlab_export_project(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        export = project.exports.create({})
        return self._serialize(export)

    async def _handle_gitlab_get_export_status(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        export = project.exports.get()
        return self._serialize(export)

    async def _handle_gitlab_get_import_status(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        return {"import_status": project.import_status}

    # =========================================================================
    # System Hooks Handlers (Admin only)
    # =========================================================================

    async def _handle_gitlab_list_system_hooks(self, args: dict) -> Any:
        hooks = self._gl.hooks.list()
        return self._serialize_list(hooks)

    async def _handle_gitlab_create_system_hook(self, args: dict) -> Any:
        data = self._filter_params(args, ["url", "token", "push_events", "tag_push_events",
                                           "merge_requests_events", "repository_update_events"])
        hook = self._gl.hooks.create(data)
        return self._serialize(hook)

    async def _handle_gitlab_delete_system_hook(self, args: dict) -> Any:
        self._gl.hooks.delete(args["hook_id"])
        return {"status": "deleted", "hook_id": args["hook_id"]}

    # =========================================================================
    # Epics Handlers (Premium)
    # =========================================================================

    async def _handle_gitlab_list_group_epics(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        params = self._filter_params(args, ["state", "labels", "author_id", "search", "per_page"])
        epics = group.epics.list(**params)
        return self._serialize_list(epics)

    async def _handle_gitlab_get_epic(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        epic = group.epics.get(args["epic_iid"])
        return self._serialize(epic)

    async def _handle_gitlab_create_epic(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        data = self._filter_params(args, ["title", "description", "labels", "start_date", "end_date", "confidential"])
        epic = group.epics.create(data)
        return self._serialize(epic)

    async def _handle_gitlab_update_epic(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        epic = group.epics.get(args["epic_iid"])
        for key in ["title", "description", "labels", "state_event"]:
            if key in args and args[key] is not None:
                setattr(epic, key, args[key])
        epic.save()
        return self._serialize(epic)

    async def _handle_gitlab_delete_epic(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        group.epics.delete(args["epic_iid"])
        return {"status": "deleted", "epic_iid": args["epic_iid"]}

    async def _handle_gitlab_list_epic_issues(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        epic = group.epics.get(args["epic_iid"])
        issues = epic.issues.list()
        return self._serialize_list(issues)

    async def _handle_gitlab_add_epic_issue(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        epic = group.epics.get(args["epic_iid"])
        issue = epic.issues.create({"issue_id": args["issue_id"]})
        return self._serialize(issue)

    async def _handle_gitlab_remove_epic_issue(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        epic = group.epics.get(args["epic_iid"])
        epic.issues.delete(args["epic_issue_id"])
        return {"status": "removed", "epic_issue_id": args["epic_issue_id"]}

    async def _handle_gitlab_list_epic_notes(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        epic = group.epics.get(args["epic_iid"])
        notes = epic.notes.list()
        return self._serialize_list(notes)

    async def _handle_gitlab_create_epic_note(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        epic = group.epics.get(args["epic_iid"])
        note = epic.notes.create({"body": args["body"]})
        return self._serialize(note)

    async def _handle_gitlab_list_epic_discussions(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        epic = group.epics.get(args["epic_iid"])
        discussions = epic.discussions.list()
        return self._serialize_list(discussions)

    async def _handle_gitlab_create_epic_discussion(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        epic = group.epics.get(args["epic_iid"])
        discussion = epic.discussions.create({"body": args["body"]})
        return self._serialize(discussion)

    async def _handle_gitlab_list_related_epics(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        epic = group.epics.get(args["epic_iid"])
        related = epic.related_epics.list()
        return self._serialize_list(related)

    # =========================================================================
    # MR Pipelines Handlers
    # =========================================================================

    async def _handle_gitlab_list_merge_request_pipelines(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        params = self._filter_params(args, ["per_page"])
        pipelines = mr.pipelines.list(**params)
        return self._serialize_list(pipelines)

    async def _handle_gitlab_create_merge_request_pipeline(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        pipeline = mr.pipelines.create({})
        return self._serialize(pipeline)

    # =========================================================================
    # MR Reviewers Handlers
    # =========================================================================

    async def _handle_gitlab_list_merge_request_reviewers(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        return mr.attributes.get("reviewers", [])

    async def _handle_gitlab_add_merge_request_reviewer(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        mr.reviewer_ids = args["reviewer_ids"]
        mr.save()
        return {"status": "reviewers_updated", "reviewer_ids": args["reviewer_ids"]}

    # =========================================================================
    # Project Boards Handlers
    # =========================================================================

    async def _handle_gitlab_list_project_boards(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        boards = project.boards.list()
        return self._serialize_list(boards)

    async def _handle_gitlab_get_project_board(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        board = project.boards.get(args["board_id"])
        return self._serialize(board)

    async def _handle_gitlab_create_project_board(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        board = project.boards.create({"name": args["name"]})
        return self._serialize(board)

    async def _handle_gitlab_delete_project_board(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.boards.delete(args["board_id"])
        return {"status": "deleted", "board_id": args["board_id"]}

    async def _handle_gitlab_list_board_lists(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        board = project.boards.get(args["board_id"])
        lists = board.lists.list()
        return self._serialize_list(lists)

    async def _handle_gitlab_create_board_list(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        board = project.boards.get(args["board_id"])
        lst = board.lists.create({"label_id": args["label_id"]})
        return self._serialize(lst)

    async def _handle_gitlab_delete_board_list(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        board = project.boards.get(args["board_id"])
        board.lists.delete(args["list_id"])
        return {"status": "deleted", "list_id": args["list_id"]}

    async def _handle_gitlab_list_group_boards(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        boards = group.boards.list()
        return self._serialize_list(boards)

    async def _handle_gitlab_get_group_board(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        board = group.boards.get(args["board_id"])
        return self._serialize(board)

    # =========================================================================
    # Project Forks Handlers
    # =========================================================================

    async def _handle_gitlab_list_project_forks(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = self._filter_params(args, ["archived", "visibility", "order_by", "sort", "per_page"])
        forks = project.forks.list(**params)
        return self._serialize_list(forks)

    # =========================================================================
    # File Blame Handlers
    # =========================================================================

    async def _handle_gitlab_get_file_blame(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        ref = args.get("ref", "main")
        blame = project.files.blame(file_path=args["file_path"], ref=ref)
        return blame

    # =========================================================================
    # Repository Archive Handlers
    # =========================================================================

    async def _handle_gitlab_get_repository_archive(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = {}
        if "sha" in args:
            params["sha"] = args["sha"]
        if "format" in args:
            params["format"] = args["format"]
        # Returns archive info, actual download handled by client
        return {
            "project_id": args["id"],
            "download_url": f"{self._gl.url}/api/v4/projects/{project.id}/repository/archive",
            "params": params,
        }

    # =========================================================================
    # Resource Events Handlers
    # =========================================================================

    async def _handle_gitlab_list_issue_label_events(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        issue = project.issues.get(args["issue_iid"])
        events = issue.resourcelabelevents.list()
        return self._serialize_list(events)

    async def _handle_gitlab_list_merge_request_label_events(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        events = mr.resourcelabelevents.list()
        return self._serialize_list(events)

    async def _handle_gitlab_list_issue_state_events(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        issue = project.issues.get(args["issue_iid"])
        events = issue.resourcestateevents.list()
        return self._serialize_list(events)

    async def _handle_gitlab_list_merge_request_state_events(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        events = mr.resourcestateevents.list()
        return self._serialize_list(events)

    async def _handle_gitlab_list_issue_milestone_events(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        issue = project.issues.get(args["issue_iid"])
        events = issue.resourcemilestoneevents.list()
        return self._serialize_list(events)

    async def _handle_gitlab_list_merge_request_milestone_events(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        events = mr.resourcemilestoneevents.list()
        return self._serialize_list(events)

    # =========================================================================
    # Personal Access Tokens Handlers
    # =========================================================================

    async def _handle_gitlab_list_personal_access_tokens(self, args: dict) -> Any:
        params = self._filter_params(args, ["user_id", "state", "per_page"])
        tokens = self._gl.personal_access_tokens.list(**params)
        return self._serialize_list(tokens)

    async def _handle_gitlab_get_personal_access_token(self, args: dict) -> Any:
        token = self._gl.personal_access_tokens.get(args["token_id"])
        return self._serialize(token)

    async def _handle_gitlab_revoke_personal_access_token(self, args: dict) -> Any:
        self._gl.personal_access_tokens.delete(args["token_id"])
        return {"status": "revoked", "token_id": args["token_id"]}

    # =========================================================================
    # Group Access Tokens Handlers
    # =========================================================================

    async def _handle_gitlab_list_group_access_tokens(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        tokens = group.access_tokens.list()
        return self._serialize_list(tokens)

    async def _handle_gitlab_create_group_access_token(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        data = self._filter_params(args, ["name", "scopes", "access_level", "expires_at"])
        token = group.access_tokens.create(data)
        return self._serialize(token)

    async def _handle_gitlab_revoke_group_access_token(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        group.access_tokens.delete(args["token_id"])
        return {"status": "revoked", "token_id": args["token_id"]}

    # =========================================================================
    # Audit Events Handlers (Premium)
    # =========================================================================

    async def _handle_gitlab_list_project_audit_events(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = self._filter_params(args, ["created_after", "created_before", "per_page"])
        events = project.audit_events.list(**params)
        return self._serialize_list(events)

    async def _handle_gitlab_get_project_audit_event(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        event = project.audit_events.get(args["audit_event_id"])
        return self._serialize(event)

    async def _handle_gitlab_list_group_audit_events(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        params = self._filter_params(args, ["created_after", "created_before", "per_page"])
        events = group.audit_events.list(**params)
        return self._serialize_list(events)

    async def _handle_gitlab_list_instance_audit_events(self, args: dict) -> Any:
        params = self._filter_params(args, ["created_after", "created_before", "per_page"])
        events = self._gl.audit_events.list(**params)
        return self._serialize_list(events)

    # =========================================================================
    # Feature Flags Handlers
    # =========================================================================

    async def _handle_gitlab_list_feature_flags(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = self._filter_params(args, ["scope", "per_page"])
        flags = project.feature_flags.list(**params)
        return self._serialize_list(flags)

    async def _handle_gitlab_get_feature_flag(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        flag = project.feature_flags.get(args["name"])
        return self._serialize(flag)

    async def _handle_gitlab_create_feature_flag(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = self._filter_params(args, ["name", "description", "active", "strategies"])
        flag = project.feature_flags.create(data)
        return self._serialize(flag)

    async def _handle_gitlab_update_feature_flag(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        flag = project.feature_flags.get(args["name"])
        for key in ["description", "active"]:
            if key in args and args[key] is not None:
                setattr(flag, key, args[key])
        flag.save()
        return self._serialize(flag)

    async def _handle_gitlab_delete_feature_flag(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.feature_flags.delete(args["name"])
        return {"status": "deleted", "name": args["name"]}

    # =========================================================================
    # Cluster Agents Handlers
    # =========================================================================

    async def _handle_gitlab_list_cluster_agents(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = self._filter_params(args, ["per_page"])
        agents = project.cluster_agents.list(**params)
        return self._serialize_list(agents)

    async def _handle_gitlab_get_cluster_agent(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        agent = project.cluster_agents.get(args["agent_id"])
        return self._serialize(agent)

    async def _handle_gitlab_create_cluster_agent(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        agent = project.cluster_agents.create({"name": args["name"]})
        return self._serialize(agent)

    async def _handle_gitlab_delete_cluster_agent(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.cluster_agents.delete(args["agent_id"])
        return {"status": "deleted", "agent_id": args["agent_id"]}

    async def _handle_gitlab_list_cluster_agent_tokens(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        agent = project.cluster_agents.get(args["agent_id"])
        tokens = agent.tokens.list()
        return self._serialize_list(tokens)

    async def _handle_gitlab_create_cluster_agent_token(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        agent = project.cluster_agents.get(args["agent_id"])
        data = self._filter_params(args, ["name", "description"])
        token = agent.tokens.create(data)
        return self._serialize(token)

    async def _handle_gitlab_revoke_cluster_agent_token(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        agent = project.cluster_agents.get(args["agent_id"])
        agent.tokens.delete(args["token_id"])
        return {"status": "revoked", "token_id": args["token_id"]}

    # =========================================================================
    # Pages Domains Handlers
    # =========================================================================

    async def _handle_gitlab_list_pages_domains(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        domains = project.pages_domains.list()
        return self._serialize_list(domains)

    async def _handle_gitlab_get_pages_domain(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        domain = project.pages_domains.get(args["domain"])
        return self._serialize(domain)

    async def _handle_gitlab_create_pages_domain(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        data = self._filter_params(args, ["domain", "certificate", "key"])
        domain = project.pages_domains.create(data)
        return self._serialize(domain)

    async def _handle_gitlab_update_pages_domain(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        domain = project.pages_domains.get(args["domain"])
        for key in ["certificate", "key"]:
            if key in args and args[key] is not None:
                setattr(domain, key, args[key])
        domain.save()
        return self._serialize(domain)

    async def _handle_gitlab_delete_pages_domain(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        project.pages_domains.delete(args["domain"])
        return {"status": "deleted", "domain": args["domain"]}

    # =========================================================================
    # Group Badges Handlers
    # =========================================================================

    async def _handle_gitlab_list_group_badges(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        badges = group.badges.list()
        return self._serialize_list(badges)

    async def _handle_gitlab_create_group_badge(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        data = self._filter_params(args, ["link_url", "image_url", "name"])
        badge = group.badges.create(data)
        return self._serialize(badge)

    async def _handle_gitlab_delete_group_badge(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        group.badges.delete(args["badge_id"])
        return {"status": "deleted", "badge_id": args["badge_id"]}

    # =========================================================================
    # Merge Trains Handlers (Premium)
    # =========================================================================

    async def _handle_gitlab_list_merge_trains(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        params = self._filter_params(args, ["scope", "per_page"])
        trains = project.merge_trains.list(**params)
        return self._serialize_list(trains)

    async def _handle_gitlab_get_merge_train(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        return mr.merge_train()

    async def _handle_gitlab_add_to_merge_train(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        mr = project.mergerequests.get(args["mr_iid"])
        params = self._filter_params(args, ["when_pipeline_succeeds", "squash"])
        result = mr.merge_train_add(**params)
        return result

    # =========================================================================
    # Group Hooks Handlers
    # =========================================================================

    async def _handle_gitlab_list_group_hooks(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        hooks = group.hooks.list()
        return self._serialize_list(hooks)

    async def _handle_gitlab_get_group_hook(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        hook = group.hooks.get(args["hook_id"])
        return self._serialize(hook)

    async def _handle_gitlab_create_group_hook(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        data = self._filter_params(args, [
            "url", "push_events", "merge_requests_events", "issues_events",
            "confidential_issues_events", "tag_push_events", "note_events",
            "job_events", "pipeline_events", "wiki_page_events",
            "deployment_events", "releases_events", "enable_ssl_verification", "token"
        ])
        hook = group.hooks.create(data)
        return self._serialize(hook)

    async def _handle_gitlab_delete_group_hook(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        group.hooks.delete(args["hook_id"])
        return {"status": "deleted", "hook_id": args["hook_id"]}

    # =========================================================================
    # Group Labels Handlers
    # =========================================================================

    async def _handle_gitlab_list_group_labels(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        params = self._filter_params(args, ["per_page"])
        labels = group.labels.list(**params)
        return self._serialize_list(labels)

    async def _handle_gitlab_create_group_label(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        data = self._filter_params(args, ["name", "color", "description"])
        label = group.labels.create(data)
        return self._serialize(label)

    async def _handle_gitlab_delete_group_label(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        group.labels.delete(args["name"])
        return {"status": "deleted", "name": args["name"]}

    # =========================================================================
    # Group Milestones Handlers
    # =========================================================================

    async def _handle_gitlab_list_group_milestones(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        params = self._filter_params(args, ["state", "search", "per_page"])
        milestones = group.milestones.list(**params)
        return self._serialize_list(milestones)

    async def _handle_gitlab_get_group_milestone(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        milestone = group.milestones.get(args["milestone_id"])
        return self._serialize(milestone)

    async def _handle_gitlab_create_group_milestone(self, args: dict) -> Any:
        group = self._gl.groups.get(args["id"])
        data = self._filter_params(args, ["title", "description", "due_date", "start_date"])
        milestone = group.milestones.create(data)
        return self._serialize(milestone)

    # =========================================================================
    # Personal Snippets Handlers
    # =========================================================================

    async def _handle_gitlab_list_personal_snippets(self, args: dict) -> Any:
        params = self._filter_params(args, ["per_page"])
        snippets = self._gl.snippets.list(**params)
        return self._serialize_list(snippets)

    async def _handle_gitlab_get_personal_snippet(self, args: dict) -> Any:
        snippet = self._gl.snippets.get(args["snippet_id"])
        return self._serialize(snippet)

    async def _handle_gitlab_create_personal_snippet(self, args: dict) -> Any:
        data = self._filter_params(args, ["title", "file_name", "content", "visibility", "description"])
        snippet = self._gl.snippets.create(data)
        return self._serialize(snippet)

    async def _handle_gitlab_delete_personal_snippet(self, args: dict) -> Any:
        self._gl.snippets.delete(args["snippet_id"])
        return {"status": "deleted", "snippet_id": args["snippet_id"]}

    # =========================================================================
    # Application Settings Handlers (Admin)
    # =========================================================================

    async def _handle_gitlab_get_application_settings(self, args: dict) -> Any:
        settings = self._gl.settings.get()
        return self._serialize(settings)

    async def _handle_gitlab_update_application_settings(self, args: dict) -> Any:
        settings = self._gl.settings.get()
        for key in ["default_branch_protection", "default_project_visibility",
                    "default_group_visibility", "signup_enabled"]:
            if key in args and args[key] is not None:
                setattr(settings, key, args[key])
        settings.save()
        return self._serialize(settings)

    # =========================================================================
    # License Handlers (Admin)
    # =========================================================================

    async def _handle_gitlab_get_license(self, args: dict) -> Any:
        license_info = self._gl.licenses.get()
        return self._serialize(license_info)

    async def _handle_gitlab_list_license_history(self, args: dict) -> Any:
        licenses = self._gl.licenses.list()
        return self._serialize_list(licenses)

    # =========================================================================
    # Project Statistics Handlers
    # =========================================================================

    async def _handle_gitlab_get_project_statistics(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"], statistics=True)
        return project.attributes.get("statistics", {})

    async def _handle_gitlab_get_project_languages(self, args: dict) -> Any:
        project = self._gl.projects.get(args["id"])
        return project.languages()
