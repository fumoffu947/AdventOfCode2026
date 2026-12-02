"""Day 1: Dusty Shed

https://adventofcode.com/2026/day/1
"""

import math

DAY = 1


def solve(file):
    stuff_ids = [int(line.strip()) for line in file.readlines() if len(line.strip()) > 0]
    
    ids_count = {}
    for id in stuff_ids:
        ids_count[id] = ids_count.get(id, 0) + 1
        

    sorted_ids = sorted(ids_count.items(), key=lambda item: item[1])

    part_1 = math.prod([id for id, _ in sorted_ids[-3:]])
    part_2 = math.prod([id for id, _ in sorted_ids[:3]])

    print(f"The product of the most common items is: {part_1}")
    print(f"The product of the lest common items is: {part_2}")
