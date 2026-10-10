# Sanitized n8n Workflow A and B references

The repository includes two **sanitized, inactive, architecture-preserving workflow references**:

- `sanitized/Workflow_A_Synthetic_Sandbox.json` — 16 nodes
- `sanitized/Workflow_B_Synthetic_Sandbox.json` — 10 nodes

The exports preserve major n8n nodes, their connections, JavaScript transformation code, and SQL orchestration, while intentionally removing:
- n8n credential links and instance metadata
- private Google Drive folder reference
- real friend/family exact-match names and project-specific merchant names
- original workflow/node identifiers
- original PostgreSQL schema names (replaced with `gpay_synthetic_a` and `gpay_synthetic_b`)

**These are not plug-and-play demos.** They require separately provisioned synthetic databases, proper stored functions, matching XLSX statement layout, test credentials, and validation. Do not connect either reference export to your real GPay services. The repository's Python/CSV demo is runnable separately.
