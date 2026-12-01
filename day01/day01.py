#!/usr/bin/env python3
occurances = {}

with open("./day01/day01-input.txt") as f:
    for id in [int(n) for n in f.read().split("\n")]:
        if id in occurances:
            occurances[id] += 1
        else:
            occurances[id] = 1

keys_list = list(dict(sorted(occurances.items(), key=lambda item: item[1])).keys()) # sort dict by values and make a list of its keys

print(keys_list[-1] * keys_list[-2] * keys_list[-3])
print(keys_list[0] * keys_list[1] * keys_list[2])
