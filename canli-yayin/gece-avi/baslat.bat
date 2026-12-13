@echo off
REM Gece Avi oyununu bilgisayarda yerel sunucuyla acar (Python gerekir: python.org)
cd /d %~dp0
start "" http://localhost:8080/?test=1
python -m http.server 8080
