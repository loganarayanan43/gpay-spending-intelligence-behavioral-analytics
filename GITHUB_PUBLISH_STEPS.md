# Repository publishing and updating

The GitHub repo is created and starts **private**. Uploaded files use only fictional examples and project documentation.

## Adding the full local synthetic CSV/XLSX package
Download the [synthetic portfolio ZIP from the ChatGPT conversation] or the provided `GPay_Spending_Intelligence_GitHub_Safe.zip` artifact. Extract it into a **new directory**, never the original `C:\gpay-analytics` folder. Audit the extracted files before copying additional sample files.

Using GitHub Desktop: File -> Clone repository -> choose the new private repo -> copy the reviewed synthetic project files into that cloned folder -> review **Changes** -> commit -> Push origin.

Using PowerShell after Git is installed:
```powershell
git clone https://github.com/loganarayanan43/gpay-spending-intelligence-behavioral-analytics.git
cd gpay-spending-intelligence-behavioral-analytics
# Copy only reviewed synthetic data and code into this clone.
git status
git add .
git diff --cached --stat
git commit -m "Add vetted synthetic project files"
git push origin main
```
DO NOT overwrite the README without reviewing its claims first. Never add real GPay files or database exports.
