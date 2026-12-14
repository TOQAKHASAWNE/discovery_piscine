#!/usr/bin/env python3
table = 0

while table <= 10:
    line = f"Table of {table}:"
    i = 0
    while i <= 10:
        line += f" {table * i}"
        i += 1
    print(line)
    table += 1
