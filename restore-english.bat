@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
set COMMIT=72399a7754e02186476e73f0bc09357c31bccafe
where py >nul 2>nul && (set PY=py -3) || (where python >nul 2>nul && (set PY=python) || (
  echo Python is not installed. Install it from https://www.python.org/downloads/ ^(check "Add to PATH"^) and run again.
  pause & exit /b 1))
if not exist tool\app\dreame_client.py (
  echo Downloading the cloud client...
  curl -L -o tool.zip https://codeload.github.com/SashaEee/Trouver_audio_install/zip/%COMMIT% || (echo Download failed & pause & exit /b 1)
  tar -xf tool.zip && ren Trouver_audio_install-%COMMIT% tool && del tool.zip
)
if not exist tool\venv\Scripts\python.exe (
  %PY% -m venv tool\venv
  tool\venv\Scripts\python -m pip install -q requests urllib3
)
echo Restoring the original English voice. Type your Dreame app email and password.
tool\venv\Scripts\python install_pack.py english
echo.
pause
