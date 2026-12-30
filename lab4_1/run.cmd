@echo off
title Eltex-Lab41
mode con cols=92 lines=16
cls
cd /d "%~dp0"
echo ipconfig /all   [Wi-Fi]
powershell -NoProfile -Command "ipconfig /all | Select-String 'Intel\(R\) Wi-Fi' -Context 0,12 | ForEach-Object { $_.Line; $_.Context.PostContext } | Where-Object {$_ -notmatch 'IPv6|Lease|Autoconfig'}"

pause
