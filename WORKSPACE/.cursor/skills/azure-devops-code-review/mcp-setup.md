# MCP Setup for Azure DevOps Code Review

This skill requires **two** MCP servers. If you are setting up from scratch, follow all five steps below. If the standard AzDO MCP is already connected, start at Step 1.

## What you are setting up

| Server | Cursor name | What it provides |
|---|---|---|
| `@azure-devops/mcp` (Microsoft) | `user-AzureDevops` | PR metadata, work items, threads, posting comments |
| `ado-pr-tools` (custom) | `user-ado-pr-tools` | PR changed file list + file content at ref — no local clone needed |

The custom extension fills two gaps in the standard server: listing which files changed in a PR, and reading file content at a specific commit or branch, both via the AzDO API without requiring a local git checkout.

A global context rule (`azure-devops-context.mdc`) pre-loads your organization's repo UUIDs so the AI never needs to look them up during a review.

### Prerequisites

- Node.js 18+ — verify with `node --version`
- Azure CLI installed and authenticated — run `az login` if not already done

---

## Step 1 — Create the custom server directory and files

Create `%USERPROFILE%\.cursor\ado-pr-tools\` and add these two files:

#### `package.json`

```json
{
  "name": "ado-pr-tools",
  "version": "1.0.0",
  "type": "module",
  "description": "Supplementary Azure DevOps MCP tools for PR diff operations",
  "main": "index.js",
  "scripts": { "start": "node index.js" },
  "dependencies": {
    "@modelcontextprotocol/sdk": "latest",
    "zod": "latest"
  }
}
```

#### `index.js`

```javascript
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import { execSync } from 'child_process';
import { z } from 'zod';

// Set ADO_ORG and ADO_PROJECT in your environment or in the mcp.json env block.
const ORG = process.env.ADO_ORG;
const PROJECT = process.env.ADO_PROJECT;
if (!ORG || !PROJECT) throw new Error('ADO_ORG and ADO_PROJECT environment variables are required.');

const ADO_RESOURCE_ID = '499b84ac-1321-427f-aa17-267ca6975798';
const API_VERSION = '7.1';
const BASE_URL = `https://dev.azure.com/${ORG}/${encodeURIComponent(PROJECT)}/_apis/git`;

let tokenCache = null;

function getToken() {
  const now = Date.now();
  if (tokenCache && now < tokenCache.expiresAt - 60_000) return tokenCache.token;
  try {
    const raw = execSync(
      `az account get-access-token --resource ${ADO_RESOURCE_ID}`,
      { encoding: 'utf8' }
    );
    const parsed = JSON.parse(raw);
    tokenCache = { token: parsed.accessToken, expiresAt: new Date(parsed.expiresOn).getTime() };
    return tokenCache.token;
  } catch (err) {
    throw new Error(`Failed to get Azure CLI token. Run 'az login' and try again. Details: ${err.message}`);
  }
}

async function adoGet(repoPath, params = {}) {
  const url = new URL(`${BASE_URL}/${repoPath}`);
  url.searchParams.set('api-version', API_VERSION);
  for (const [k, v] of Object.entries(params)) url.searchParams.set(k, String(v));
  const response = await fetch(url.toString(), {
    headers: { Authorization: `Bearer ${getToken()}` },
  });
  if (!response.ok) throw new Error(`ADO API ${response.status}: ${await response.text()}`);
  return response;
}

const CHANGE_TYPE_NUM = {
  1: 'add', 2: 'edit', 4: 'encoding', 8: 'rename',
  16: 'delete', 32: 'undelete', 64: 'branch', 128: 'merge',
};

const server = new McpServer({ name: 'ado-pr-tools', version: '1.0.0' });

server.tool(
  'repo_get_pull_request_changed_files',
  'Returns files changed in a PR (latest iteration) with change type. Works without a local clone.',
  {
    repositoryId: z.string().describe('UUID of the repository.'),
    pullRequestId: z.number().describe('ID of the pull request.'),
  },
  async ({ repositoryId, pullRequestId }) => {
    const iterRes = await adoGet(`repositories/${repositoryId}/pullRequests/${pullRequestId}/iterations`);
    const iterations = await iterRes.json();
    if (!iterations.value?.length) return { content: [{ type: 'text', text: '[]' }] };
    const latestItId = iterations.value.at(-1).id;
    const changesRes = await adoGet(
      `repositories/${repositoryId}/pullRequests/${pullRequestId}/iterations/${latestItId}/changes`
    );
    const changes = await changesRes.json();
    const files = (changes.changeEntries ?? [])
      .filter(c => c.item?.path)
      .map(c => ({
        path: c.item.path,
        changeType: typeof c.changeType === 'number'
          ? (CHANGE_TYPE_NUM[c.changeType] ?? `unknown(${c.changeType})`)
          : String(c.changeType),
      }));
    return { content: [{ type: 'text', text: JSON.stringify(files, null, 2) }] };
  }
);

server.tool(
  'repo_get_file_at_ref',
  'Returns raw file content at a commit SHA or branch. Use alongside repo_get_pull_request_changed_files to read before/after state without a local clone.',
  {
    repositoryId: z.string().describe('UUID of the repository.'),
    path: z.string().describe('File path, e.g. /src/foo.ts'),
    version: z.string().describe('A commit SHA or branch name.'),
    versionType: z.enum(['commit', 'branch']).default('commit'),
  },
  async ({ repositoryId, path, version, versionType }) => {
    const base = new URL(`${BASE_URL}/repositories/${repositoryId}/items`);
    base.searchParams.set('api-version', API_VERSION);
    base.searchParams.set('path', path);
    base.searchParams.set('versionDescriptor.version', version);
    base.searchParams.set('versionDescriptor.versionType', versionType);
    const response = await fetch(base.toString() + '&$format=text', {
      headers: { Authorization: `Bearer ${getToken()}` },
    });
    if (!response.ok) throw new Error(`ADO API ${response.status}`);
    return { content: [{ type: 'text', text: await response.text() }] };
  }
);

const transport = new StdioServerTransport();
await server.connect(transport);
```

---

## Step 2 — Install dependencies

Open a terminal in `%USERPROFILE%\.cursor\ado-pr-tools\` and run:

```powershell
npm install
```

---

## Step 3 — Register both servers in `mcp.json`

Open `%USERPROFILE%\.cursor\mcp.json` (create it if it doesn't exist) and add both servers. Replace the placeholder values with your organization's details:

```json
{
  "servers": {
    "AzureDevops": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@azure-devops/mcp", "<YOUR_ADO_ORG>", "--authentication", "azcli"]
    },
    "ado-pr-tools": {
      "type": "stdio",
      "command": "node",
      "args": ["C:\\Users\\<YOUR_USERNAME>\\.cursor\\ado-pr-tools\\index.js"],
      "env": {
        "ADO_ORG": "<YOUR_ADO_ORG>",
        "ADO_PROJECT": "<YOUR_ADO_PROJECT>"
      }
    }
  }
}
```

> Replace `<YOUR_USERNAME>` with your Windows username (`echo %USERPROFILE%`), `<YOUR_ADO_ORG>` with your AzDO organization slug, and `<YOUR_ADO_PROJECT>` with your project name.

---

## Step 4 — Install the global context rule

The context rule pre-loads your org's repository UUIDs so the AI never needs to look them up during a review. Create `%USERPROFILE%\.cursor\rules\azure-devops-context.mdc` using the template below, filling in your organization's values.

To find a repository's UUID: go to the repo in AzDO → **Settings** → **Repository** — the UUID is in the URL. You can also call `repo_get_repo_by_name_or_id` once to retrieve it.

```markdown
---
description: Azure DevOps project and repository constants for <YOUR_ORG>
alwaysApply: true
---

# Azure DevOps Context — <YOUR_ORG>

**Organization:** `<YOUR_ADO_ORG>` | **Project:** `<YOUR_ADO_PROJECT>` (ID: `<PROJECT_UUID>`) | **MCP server:** `user-AzureDevops`

When using the MCP server, use repository UUIDs directly — do not call `repo_get_repo_by_name_or_id`.

## Repository UUIDs

| Repository | UUID | Default Branch | Notes |
|---|---|---|---|
| <repo-name> | `<uuid>` | `main` | |
| <repo-name> | `<uuid>` | `main` | |
```

> This file lives in `%USERPROFILE%\.cursor\rules\` — it is **global to Cursor** and applies across all repositories automatically.

---

## Step 5 — Restart Cursor and verify

Restart Cursor completely. In **Settings → MCP**, both servers should appear connected:

| Server Name | Expected Status |
|---|---|
| `user-AzureDevops` | ✅ Connected |
| `user-ado-pr-tools` | ✅ Connected |

> Cursor automatically prefixes all custom server names with `user-`, so `ado-pr-tools` appears as `user-ado-pr-tools`.

---

## Key tools this skill uses

Once both servers are connected, the skill calls the following tools:

| Tool | Server | Purpose |
|---|---|---|
| `repo_get_pull_request_by_id` | `user-AzureDevops` | Fetch PR metadata and linked work items |
| `repo_list_pull_request_threads` | `user-AzureDevops` | Read existing review comments |
| `repo_create_pull_request_thread` | `user-AzureDevops` | Post inline findings as PR comments |
| `wit_get_work_item` | `user-AzureDevops` | Read the linked work item / acceptance criteria |
| `repo_get_pull_request_changed_files` | `user-ado-pr-tools` | List files changed in the PR — no local clone needed |
| `repo_get_file_at_ref` | `user-ado-pr-tools` | Read file content at a specific commit or branch |

---

## Fallback (no `ado-pr-tools` available)

If `user-ado-pr-tools` is not configured, the skill falls back to local git operations:

```powershell
git diff origin/<target>...origin/<source>
```

This requires a local clone of the repository and that both branches are fetched.

---

## Troubleshooting

**`az` is not recognized**
Install the [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli-windows) and run `az login`.

**`user-ado-pr-tools` shows disconnected**
- Confirm `npm install` ran in `%USERPROFILE%\.cursor\ado-pr-tools\`
- Confirm the path in `mcp.json` matches your actual `%USERPROFILE%`
- Expand the server entry in Cursor Settings → MCP for the specific error

**ERR_REQUIRE_ESM or module errors**
Requires Node.js 18+. Run `node --version` to confirm.

**Skill is not triggering**
- Confirm `SKILL.md` is at `%USERPROFILE%\.cursor\skills\azure-devops-code-review\SKILL.md`
- Restart Cursor — skills are loaded at startup
- Be explicit: `"use the azure-devops-code-review skill to review PR 52603"`

**Repository UUID not found / extra round-trip at start**
The `azure-devops-context` rule is not loading. Verify `%USERPROFILE%\.cursor\rules\azure-devops-context.mdc` exists and check Cursor Settings → Rules.

**`az login` expired during a review**
Run `az login` in a terminal, then restart `user-ado-pr-tools` from Cursor Settings → MCP.
