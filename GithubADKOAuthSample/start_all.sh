#!/bin/bash

# Flaskサーバー起動（バックグラウンド、8081番）
python3 ./flask_callback.py &

# ADKエージェント起動（8080番）
adk run .

# 終了時にFlaskサーバーも停止
trap "kill %1" EXIT
