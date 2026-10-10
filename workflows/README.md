# n8n workflow exports

**Not yet published.** These files are intentionally excluded because verified sanitized Workflow A and B JSON exports have not been supplied in a safely reviewable form.

The full local architecture is documented in `docs/architecture.md`. To add workflow JSON:
1. Export locally to a *private* staging folder.
2. Remove credentials, pinned samples, Drive and webhook identifiers, names, filenames, run IDs, sample payment data and other sensitive literals.
3. Manually inspect JavaScript and SQL inside each node.
4. Validate the export in a separate test n8n instance using only synthetic data.
5. Publish the reviewed copies to `workflows/sanitized/`.

**Never upload the original private exports unchanged.**
