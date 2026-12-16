#!/usr/bin/env python3
import sys
sys.stdout.reconfigure(newline="\n")

if len(sys.argv) == 2:
    print(sys.argv[1].upper())
else:
    print("none")
