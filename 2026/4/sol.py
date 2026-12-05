#!/usr/bin/env python3

import sys
sys.path.append("..")

from argparse import ArgumentParser
from collections import defaultdict
from lib import *
from math import ceil

def parse_args():
    parser = ArgumentParser()
    parser.add_argument("--filename", default="input.txt")
    parser.add_argument("--two", action="store_true", default=False)
    parser.add_argument("--example", action="store_true", default=False)
    parser.add_argument("--debug", action="store_true", default=False)
    return parser.parse_args()

args = parse_args()

def d(msg):
    if args.debug:
        sys.stderr.write(str(msg) + "\n")

lines = read_input(filename="example.txt" if args.example else args.filename)
#board = Board(lines, filename=args.filename, example=args.example)

if args.two:
    lines = ["".join(lines)]

chars = "roygbv"

def test_pattern(pattern, line):
    d(f"test_pattern({pattern}, {line})")
    if not pattern or not line:
        return 0
    num_reps = ceil(len(line) / len(pattern))
    match_len = 0
    for char, lchar in zip(pattern * num_reps, line):
        if lchar != "?" and lchar != char:
            break
        match_len += 1
    d(f"test_pattern match_len: {match_len}")
    return match_len

def merge_and_fill(segments, pattern_len):
    d(f"merge_and_fill({segments}, {pattern_len})")
    pattern = []
    unique_colors = set()
    for segment in segments:
        for c in segment:
            if c != "?":
                unique_colors.add(c)
    unique_colors = list(unique_colors)

    if not unique_colors:
        return ["r"]

    for pos in range(0, pattern_len):
        new_pattern_element = unique_colors[0]
        for segment in segments:
            if pos < len(segment) and segment[pos] != "?":
                new_pattern_element = segment[pos]
        pattern.append(new_pattern_element)
    return pattern

def solve(line: str) -> str:
    if set(line) == set(("?")):
        return "r"
    unique_colors = set([c for c in line if c != "?"])
    pattern_len = len(unique_colors)
    pattern = []
    while pattern_len <= len(line):
        segments = []
        num_segments = ceil(len(line) / pattern_len)
        d(f"len(line): {len(line)}, pattern_len: {pattern_len}, num_segments: {num_segments}")
        for x in range(0, num_segments):
            segments.append(line[pattern_len * x : pattern_len * (x + 1)])
        d(f"segments: {segments}")
        position_colors = defaultdict(set)
        for segment in segments:
            for idx, char in enumerate(segment):
                if char == "?":
                    continue
                position_colors[idx].add(char)
        valid = True
        for pos in range(0, pattern_len):
            if len(position_colors[pos]) > 1:
                valid = False
        if valid:
            pattern = merge_and_fill(segments, pattern_len)
            if test_pattern(pattern, line) == len(line):
                return pattern

        pattern_len += 1


count = 0
for line in lines:
    result = solve(line)
    d(f"{line}, {result}")
    count += len(result)

print(count)
