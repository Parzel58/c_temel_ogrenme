$ErrorActionPreference = "Stop"

$Root = Split-Path -Parent $PSScriptRoot
$Build = Join-Path $Root "build"
New-Item -ItemType Directory -Force -Path $Build | Out-Null

$files = Get-ChildItem -Path (Join-Path $Root "temel"), (Join-Path $Root "orta"), (Join-Path $Root "zor") -Filter *.c

foreach ($file in $files) {
    $out = Join-Path $Build ($file.BaseName + ".exe")
    gcc -std=c11 -Wall -Wextra -pedantic $file.FullName -o $out
    Write-Host "OK $($file.Name)"
}

Write-Host "Derlenen dosya sayisi: $($files.Count)"
