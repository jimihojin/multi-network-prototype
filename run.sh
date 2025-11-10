#!/usr/bin/env bash
set -euo pipefail
export PYTHONPATH=.
#sudo poetry run uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
poetry run uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
