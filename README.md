# Interactive Calculator (CLI)

A simple, robust command-line calculator in Python with a REPL, strong input validation, full unit tests (100% coverage), and GitHub Actions CI.

## Setup (Windows / PowerShell)
```powershell
git clone https://github.com/<your-username>/interactive-calculator.git
cd interactive-calculator
py -3.11 -m venv .venv
.\.venv\Scripts\Activate
python -m pip install --upgrade pip
pip install -r requirements.txt
pytest
