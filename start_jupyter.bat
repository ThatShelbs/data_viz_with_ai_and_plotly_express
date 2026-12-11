@echo off
rem Double-click this file to open the course in Jupyter on Windows.
rem It installs uv (if needed), installs the course packages, and opens JupyterLab in your browser.

title Data Viz with AI + Plotly Express
cd /d "%~dp0"

rem 1. Make sure uv is installed (uv is a free tool that sets up Python for you)
where uv >nul 2>nul
if errorlevel 1 (
    echo uv is not installed yet. Installing it now from https://astral.sh/uv ...
    powershell -NoProfile -ExecutionPolicy ByPass -Command "irm https://astral.sh/uv/install.ps1 | iex"
    set "PATH=%USERPROFILE%\.local\bin;%PATH%"
)
where uv >nul 2>nul
if errorlevel 1 (
    echo.
    echo Could not install uv. Install it by hand from https://docs.astral.sh/uv/ and try again.
    pause
    exit /b 1
)

rem 2. Install Python and the course packages (fast after the first time)
echo Installing the course packages. The first run takes a minute or two...
uv sync
if errorlevel 1 (
    echo.
    echo Something went wrong installing the packages. Scroll up to see the error.
    pause
    exit /b 1
)

rem 3. Make a "Start Jupyter" shortcut with the Jupyter logo next to this file (first run only)
set "ICON=%~dp0.venv\Lib\site-packages\jupyter_server\static\favicon.ico"
if not exist "Start Jupyter.lnk" if exist "%ICON%" (
    powershell -NoProfile -Command "$s = (New-Object -ComObject WScript.Shell).CreateShortcut('%~dp0Start Jupyter.lnk'); $s.TargetPath = '%~f0'; $s.WorkingDirectory = '%~dp0'; $s.IconLocation = '%ICON%'; $s.Save()"
)

rem 4. Open JupyterLab. Keep this window open while you work, close it when you are done.
echo.
echo Opening JupyterLab in your browser. Keep this window open while you work.
echo When you are done, close this window (or press Ctrl + C).
echo.
uv run jupyter lab
pause
