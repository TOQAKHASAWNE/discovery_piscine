#!/usr/bin/env python3
import sys
sys.stdout.reconfigure(newline="\n")

if len(sys.argv) > 1:
    print(sys.argv[1])
else:
    print("none")
