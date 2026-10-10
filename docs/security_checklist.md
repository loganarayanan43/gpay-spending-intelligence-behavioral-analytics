# Privacy checklist before sharing

- [ ] Confirm **only** synthetic payment data is tracked in Git.
- [ ] Exclude personal statements, genuine UPI IDs, real bank details, real counterparties, and source filenames.
- [ ] Exclude `.env`, tokens, private keys, database backups and PBIX embedded private data.
- [ ] Check n8n JSON for credential references, pinned data, webhook IDs, Drive folder IDs and SQL/JS literals that contain private samples.
- [ ] Review commit history too; deleting a tracked secret from the newest commit is not enough.
- [ ] Keep repository private until fully reviewed.
- [ ] Never copy private runtime `gpay_v2` data to the synthetic demo tables.
- [ ] Run local tests and manual privacy review.
- [ ] If a credential was exposed, revoke/rotate it.
