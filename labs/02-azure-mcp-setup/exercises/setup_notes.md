# Lab 02 Setup Notes

I configured Azure MCP setup in this repository and validated the core prerequisites.

## Steps completed

1. Verified Azure CLI is installed and available in the Codespaces terminal.
2. Authenticated Azure CLI with a service principal due Conditional Access restrictions on user login.
3. Confirmed account context in CLI and validated subscription visibility checks used by the lab verifier.
4. Added MCP server configuration at `.vscode/mcp.json` with an `azure` server entry.
5. Configured the MCP server command to run with `npx -y @azure/mcp@latest`.
6. Verified Node.js runtime requirements and switched to Node 20 for MCP package compatibility.
7. Re-ran the lab verification script to confirm improved test coverage.

## Notes

- User-based `az login` was blocked by tenant Conditional Access (AADSTS53003).
- Service principal auth was used as an approved workaround.
- Resource group listing still depends on subscription-level RBAC assignment.

## Validation commands

```bash
az account show
python3 labs/02-azure-mcp-setup/test_lab02.py
```
