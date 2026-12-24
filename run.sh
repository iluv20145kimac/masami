#!/usr/bin/env bash
while true; do
    echo "starting!!"
    python3 main.py
    echo "Uh oh, something caused the bot to exit"
    # restart loop, that way if it breaks it can restart, and ive seen stuff like this on quite a few things!
    sleep 0.1
done