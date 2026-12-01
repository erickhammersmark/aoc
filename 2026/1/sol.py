#!/usr/bin/env python3

import operator
import sys
sys.path.append("..")

from argparse import ArgumentParser
from collections import Counter
from functools import reduce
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


if args.alt:
    counts = {}
    for line in (int(l) for l in lines):
        if counts not in line:
            counts[line] = 0
        counts[line] += 1
    counts = list(counts.items())
    counts.sort(key=lambda x: x[1])
    if args.two:
        print(reduce(operator.mul, (c[0] for c in counts[:3])))
    else:
        print(reduce(operator.mul, (c[0] for c in counts[-3:])))
    sys.exit(0)

counts = Counter(int(line) for line in lines)

if not args.two:
    print(reduce(operator.mul, (c[0] for c in counts.most_common(3))))
else:
    print(reduce(operator.mul, (c[0] for c in counts.most_common()[-3:])))
