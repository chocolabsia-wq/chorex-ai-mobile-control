# Install chorex CLI on Windows (PowerShell)
$ErrorActionPreference = "Stop"
$SrcDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$BinDir = Join-Path $env:USERPROFILE ".chorex\bin"
New-Item -ItemType Directory -Force -Path $BinDir | Out-Null
Copy-Item (Join-Path $SrcDir "chorex.py") (Join-Path $BinDir "chorex.py") -Force
Copy-Item (Join-Path $SrcDir "chorex.cmd") (Join-Path $BinDir "chorex.cmd") -Force

$UserPath = [Environment]::GetEnvironmentVariable("Path", "User")
if (-not ($UserPath -split ";" | Where-Object { $_ -eq $BinDir })) {
    $NewPath = if ($UserPath) { "$UserPath;$BinDir" } else { $BinDir }
    [Environment]::SetEnvironmentVariable("Path", $NewPath, "User")
}
Write-Host "Installed chorex to $BinDir\chorex.cmd (restart terminal if PATH updated)."
