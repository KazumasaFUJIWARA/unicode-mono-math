$ErrorActionPreference = 'Stop'
$src = $PSScriptRoot
$dst = Join-Path $env:LOCALAPPDATA 'Microsoft\Windows\Fonts'
New-Item -ItemType Directory -Force -Path $dst | Out-Null
$key = 'HKCU:\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts'
$installed = @()
Get-ChildItem -Path $src -Filter *.ttf | ForEach-Object {
  $name   = $_.BaseName -replace '-', ' '
  $target = Join-Path $dst $_.Name
  Copy-Item $_.FullName $target -Force
  New-ItemProperty -Path $key -Name "$name (TrueType)" -Value $target -PropertyType String -Force | Out-Null
  $installed += $name
}
'INSTALLED: ' + ($installed -join ', ')
'DEST: ' + $dst
