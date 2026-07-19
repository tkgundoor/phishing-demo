# Phishing Demo — Quick Run Guide

This guide shows how to run the safe phishing simulator locally.

Prerequisites
- Python 3.9+
- Windows PowerShell terminal (you're already using it)

Setup (recommended virtual environment)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Generate YAML stubs for all 60 types:

```powershell
python generate_stubs.py
```

List available simulations:

```powershell
python -m phishing_demo.runner list
```

Run a simulation by ID (example: `01-Email-Phishing`):

```powershell
python -m phishing_demo.runner run 01-Email-Phishing
```

Run the built-in sample without generating all stubs:

```powershell
python -m phishing_demo.runner run SAMPLE-Email-Phishing
```

Notes
- The simulator is safe and does not perform network operations.
- YAML stubs are generated into `types/` and can be edited with richer scenarios.
