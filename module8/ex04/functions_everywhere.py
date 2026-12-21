#!/usr/bin/env python3
import sys

lis = sys.argv

def shrink(i):
    print(i[0:8])

def enlarge(i):
    for j in range(len(i), 8, 1):
        i = i + "Z"
    print(i)

for i in lis[1:]:
    if len(i) > 8:
        shrink(i)
    elif len(i) < 8:
        enlarge(i)
    else:
        print(i)