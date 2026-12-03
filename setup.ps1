# Creates a virtual environment in .venv, installs requirements, and runs the demo + tests.
# Usage (from D:\openworks):  powershell -ExecutionPolicy Bypass -File .\setup.ps1
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

if (-not (Test-Path ".venv")) {
    Write-Host "Creating virtual environment .venv ..."
    python -m venv .venv
}

$py = ".\.venv\Scripts\python.exe"
& $py -m pip install --upgrade pip
& $py -m pip install -r requirements.txt

Write-Host "`nRunning demo ..."
& $py demo.py

Write-Host "`nRunning all workflow tests ..."
& $py -m pytest -v

Write-Host "`nDone. Activate later with:  .\.venv\Scripts\Activate.ps1"
