#!/bin/sh
# AI House: creates a virtual environment on first run, installs the few dependencies, starts the server.
cd "$(dirname "$0")" || exit 1
command -v python3 >/dev/null 2>&1 || { echo "Python 3.10+ is needed: https://www.python.org/downloads/"; exit 1; }
[ -x .venv/bin/python ] || python3 -m venv .venv || exit 1
.venv/bin/python -m pip install -q --disable-pip-version-check -r requirements.txt || exit 1
echo "AI House: open http://127.0.0.1:8765"
exec .venv/bin/python server.py
