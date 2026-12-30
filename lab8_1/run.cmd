@echo off
title Eltex-Lab81
mode con cols=94 lines=17
cls
cd /d "%~dp0"
echo Python - TCP loopback
python -u sockets.py

pause
