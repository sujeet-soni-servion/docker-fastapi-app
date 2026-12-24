#!/bin/sh

echo "Starting Demo FastAPI Application"

gunicorn -c gunicorn.conf.py main:dockerApp