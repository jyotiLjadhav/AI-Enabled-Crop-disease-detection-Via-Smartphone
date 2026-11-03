$ErrorActionPreference = "Stop"

$here = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $here

$python = $null
if (Test-Path ".\\.venv\\Scripts\\python.exe") {
  $python = ".\\.venv\\Scripts\\python.exe"
} elseif (Test-Path ".\\venv\\Scripts\\python.exe") {
  $python = ".\\venv\\Scripts\\python.exe"
} else {
  $python = "python"
}

Write-Host "Using Python: $python"

Write-Host "1) Model inference smoke test..."
& $python .\\test_predict.py | Out-Host

Write-Host "2) Web server smoke test (GET /)..."
$out = "smoke_server_out.log"
$err = "smoke_server_err.log"
if (Test-Path $out) { Remove-Item $out -Force }
if (Test-Path $err) { Remove-Item $err -Force }

$p = Start-Process -FilePath $python -ArgumentList "app.py" -PassThru -WindowStyle Hidden -RedirectStandardOutput $out -RedirectStandardError $err
try {
  Start-Sleep -Seconds 3
  $status = (Invoke-WebRequest -UseBasicParsing "http://127.0.0.1:5000/" -TimeoutSec 10).StatusCode
  if ($status -ne 200) { throw "Expected 200, got $status" }
  Write-Host "OK: / returned 200"
} finally {
  if ($p -and -not $p.HasExited) { Stop-Process -Id $p.Id -Force }
}

Write-Host "Smoke test complete."
