@echo off
title Eltex-DNS71
mode con cols=88 lines=24
cls
cd /d "%~dp0"
echo nslookup eltex-co.ru
nslookup eltex-co.ru | findstr "Address"
echo nslookup 8.8.8.8
nslookup 8.8.8.8 | findstr "dns.google Address"
echo nslookup -type=MX eltex-co.ru
nslookup -type=MX eltex-co.ru | findstr "exchanger"
echo nslookup -type=NS eltex-co.ru
nslookup -type=NS eltex-co.ru | findstr "nameserver"

pause
