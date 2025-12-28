#!/bin/bash

PROJECT_DIR="/home/racode75/certsync"
VENV="$PROJECT_DIR/.venv/bin/activate"
PYTHON="$PROJECT_DIR/.venv/bin/python"
SCRIPT="$PROJECT_DIR/src/upload.py"
LOG="$PROJECT_DIR/logs/cron.log"

cd "$PROJECT_DIR" || exit 1
source "$VENV"
"$PYTHON" "$SCRIPT" >> "$LOG" 2>&1

