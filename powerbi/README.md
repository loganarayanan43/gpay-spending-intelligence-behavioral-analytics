# Three-page Power BI project — synthetic source package

**Recommended file:** [`GPay_Dashboard_3Page_Synthetic_Project.zip`](GPay_Dashboard_3Page_Synthetic_Project.zip).

This updated archive contains the complete **three-page report definition**, **69 original visual definitions**, and a semantic model with the original measures and relationships. Its five imported fact sources were rebuilt as embedded **synthetic Power Query tables**; original local PostgreSQL connection code was removed.

### How to try it

1. Download and extract the ZIP, keeping `GPay_Dashboard.pbip`, `GPay_Dashboard.Report/`, and `GPay_Dashboard.SemanticModel/` side by side.
2. Open `GPay_Dashboard.pbip` with Power BI Desktop supporting PBIP/TMDL.
3. Refresh if prompted. No real bank files, credentials or PostgreSQL instance are required for the embedded sample tables.
4. Check all three pages, charts, relationships, measures and data types before describing the demo as independently reproduced.

### Current verification limits

Static structure and JSON validation passed. **Opening in Power BI Desktop and refreshing the full semantic model have not been independently verified**, so import, DAX and/or visuals may require adjustment. The preview PNGs are separately recreated using synthetic CSVs; they are not actual Power BI Desktop captures.

The separately tracked `powerbi/GPay_Dashboard.pbip` and `powerbi/GPay_Dashboard.Report/` outside the ZIP are **legacy partial reference files**. Use the ZIP for the new full three-page version.

No raw financial records, real counterparties, live credentials, local settings, or cache/ABF files are included.
