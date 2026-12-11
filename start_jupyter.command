#!/bin/bash
# Double-click this file to open the course in Jupyter on a Mac (on Linux, run: bash start_jupyter.command).
# It installs uv (if needed), installs the course packages, and opens JupyterLab in your browser.

cd "$(dirname "$0")"

# 1. Make sure uv is installed (uv is a free tool that sets up Python for you)
if ! command -v uv >/dev/null 2>&1; then
    echo "uv is not installed yet. Installing it now from https://astral.sh/uv ..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
    export PATH="$HOME/.local/bin:$PATH"
fi
if ! command -v uv >/dev/null 2>&1; then
    echo "Could not install uv. Install it by hand from https://docs.astral.sh/uv/ and try again."
    read -n 1 -s -r -p "Press any key to close."
    exit 1
fi

# 2. Install Python and the course packages (fast after the first time)
echo "Installing the course packages. The first run takes a minute or two..."
if ! uv sync; then
    echo "Something went wrong installing the packages. Scroll up to see the error."
    read -n 1 -s -r -p "Press any key to close."
    exit 1
fi

# 3. Open JupyterLab. Keep this window open while you work, close it when you are done.
echo
echo "Opening JupyterLab in your browser. Keep this window open while you work."
echo "When you are done, close this window (or press Ctrl + C)."
echo
uv run jupyter lab
