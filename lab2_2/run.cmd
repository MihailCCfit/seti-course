@echo off
title Eltex-Lab22
mode con cols=92 lines=23
cls
cd /d "%~dp0"
set "demo=%TEMP%\Eltex-%RANDOM%-%RANDOM%"
mkdir "%demo%" || exit /b 1
cd /d "%demo%"
@echo on
ver
echo Ethernet>lab.txt
copy lab.txt result.txt
ren result.txt network.txt
type network.txt
dir /b *.txt

pause
