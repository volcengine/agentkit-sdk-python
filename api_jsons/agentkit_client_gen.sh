#!/bin/bash
set -e
cd "$(dirname "$0")"
uv run python ../tools/generate_agentkit_sdk.py
