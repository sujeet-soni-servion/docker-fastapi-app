#!/bin/sh

cd ./src

echo "Starting Demo FastAPI Application"

uvicorn main:dockerApp --host ${HOST:-0.0.0.0} --port ${APP_PORT:-8000} --reload