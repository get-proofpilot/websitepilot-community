#!/usr/bin/env python3
from websitepilot_community.cli import main

if __name__ == "__main__":
    raise SystemExit(main(["website"] + __import__("sys").argv[1:]))
