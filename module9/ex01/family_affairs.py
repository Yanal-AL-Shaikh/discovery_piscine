#!/usr/bin/env python3

def find_the_redheads(par1):
    return list(filter(lambda family: par1[family] == "red", par1.keys()))

dupont_family = {
    "florian": "red",
    "marie": "blond",
    "virginie": "brunette",
    "david": "red",
    "franck": "red"
}

print(find_the_redheads(dupont_family))