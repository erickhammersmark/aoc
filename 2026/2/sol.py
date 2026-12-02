#!/usr/bin/env python3

import sys
sys.path.append("..")

from argparse import ArgumentParser
from lib import *

def parse_args():
    parser = ArgumentParser()
    parser.add_argument("--filename", default="input.txt")
    parser.add_argument("--two", action="store_true", default=False)
    parser.add_argument("--example", action="store_true", default=False)
    parser.add_argument("--debug", action="store_true", default=False)
    parser.add_argument("--alt", action="store_true", default=False)
    return parser.parse_args()

args = parse_args()

def d(msg):
    if args.debug:
        sys.stderr.write(str(msg) + "\n")

lines = read_input(filename="example.txt" if args.example else args.filename)
#board = Board(lines, filename=args.filename, example=args.example)
program = lines[0].strip()

def dist(cur, wp):
    model = "roygbvroygbv"
    pos = model.index(cur)
    wp_pos = model.index(wp, pos+1)
    return wp_pos - pos

def solve(prog):
    distance = 0
    cur = "r"
    for wp in prog:
        distance += dist(cur, wp)
        #print(f"cur: {cur}, wp: {wp}, model: roygbvroygbv, dist: {dist(cur, wp)}, distance total: {distance}")
        cur = wp
    print(distance)

if args.two:
    if args.alt:
        distance = 25 + 6 * (len(program) - 5)
        print(distance)
    else:
        new_prog = []
        for color in "rvbgyo":
            new_prog.extend([color] * program.count(color))
        solve("".join(new_prog))
else:
    solve(program)
