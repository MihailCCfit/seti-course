@echo off
title Eltex-Lab51
mode con cols=94 lines=27
cls
cd /d "%~dp0"
echo ping -n 2 127.0.0.1
ping -n 2 127.0.0.1
echo tracert -d -h 3 -w 600 192.168.0.1
tracert -d -h 3 -w 600 192.168.0.1
echo route print -4
route print -4 | findstr /C:"192.168.0.0 "

pause
