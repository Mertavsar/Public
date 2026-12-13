@echo off
chcp 65001 >nul
cd /d "%~dp0"
title Gece Avi - telefon koprusu
node kopru.mjs
pause
