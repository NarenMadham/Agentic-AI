# Jira Ticket Creator Reference

Fill in these placeholders when the Jira MCP is available.

## MCP identifiers

```text
MCP server id: <jira-mcp-server-id>
MCP auth tool: <mcp_auth_tool_or_none>
Issue create tool: <create_issue_tool_name>
Project lookup tool: <list_projects_tool_or_none>
Issue type lookup tool: <list_issue_types_tool_or_none>
User lookup tool: <lookup_user_tool_or_none>
Epic/parent lookup tool: <lookup_parent_tool_or_none>
```

## Descriptor paths

```text
MCP folder: <path-to-mcps>/<jira-mcp-server-id>/
Server metadata: <path-to-mcps>/<jira-mcp-server-id>/SERVER_METADATA.json
Create issue schema: <path-to-mcps>/<jira-mcp-server-id>/tools/<create_issue_tool_name>.json
Optional lookup schema: <path-to-mcps>/<jira-mcp-server-id>/tools/<lookup_tool_name>.json
```

## Field mapping placeholders

Map the draft into the MCP schema using the real field names from the tool descriptor:

```text
projectKey -> <schema field name>
issueType -> <schema field name>
summary -> <schema field name>
description -> <schema field name>
priority -> <schema field name>
labels -> <schema field name>
components -> <schema field name>
assignee -> <schema field name>
epicOrParent -> <schema field name>
```

## Notes

- Do not call the MCP while any required placeholder is unresolved.
- If the schema expects IDs instead of display names, resolve that requirement before creation.
- If the server exposes authentication, complete auth before trying to create the ticket.
