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
    return parser.parse_args()

args = parse_args()

def d(msg):
    if args.debug:
        sys.stderr.write(str(msg) + "\n")

lines = read_input(filename="example.txt" if args.example else args.filename)
board = Board(lines, filename=args.filename, example=args.example)

count = 0
squares = []

if args.two:
    # record the positions of #s in each row
    hashpositions = [list(idx for (idx, val) in enumerate(row) if val == "#") for row in board]
    # from the top row down
    for ay, arow in enumerate(hashpositions):
        # for every # position in row ay
        for ax in arow:
            d(f"A: {ay},{ax}")
            # for every row, starting at ay
            for by, brow in enumerate(hashpositions[ay:]):
                # by will count from 0, but the first row it represents is ay
                by += ay
                # for every # position in row by
                for bx in brow:
                    # do not try to make a corner with yourself
                    if ay == by and ax == bx:
                        continue
                    d(f"B: {by},{bx}")
                    delta_x = bx - ax    # horizontal distance from the point we started from in row ay
                    delta_y = by - ay    # vertical distance from the point we started from in row ay
                    d(f"delta_x: {delta_x}")
                    d(f"delta_y: {delta_y}")
                    #
                    # Now, I know two corners of a possible square:
                    #   corner A: ay, ax
                    #   corner B: by, bx
                    #
                    # These corners are adjacent on the square.
                    #
                    # Corner C is adjacent to B and opposite A
                    # Corner D is adjacent to A and opposite B
                    #
                    # There is a right triangle whose hypotenuse is the line AB.
                    # It has sides of length delta_x and delta_y.
                    #
                    # The right triangle whose hypotenuse is the line BC also has
                    # sides of length delta_x and delta_y, but rotated 90 degrees.
                    #
                    # C = by + delta_x, bx - delta_y
                    #
                    # D = ay + delta_x, ax - delta_y
                    #
                    # I can now check for the presence of the other two corners
                    corner_c = [by + delta_x, bx - delta_y]
                    corner_d = [ay + delta_x, ax - delta_y]
                    d(f"C: {corner_c[0]},{corner_c[1]}")
                    d(f"D: {corner_d[0]},{corner_d[1]}")
                    square_set = set([(ay,ax), (by,bx), (corner_c[0], corner_c[1]), (corner_d[0], corner_d[1])])
                    if square_set in squares:
                        print(f"DUP: {square_set}")
                        continue
                    # is corner C's row even a row?
                    if corner_c[0] >= 0 and corner_c[0] < len(hashpositions):
                        d(f"row cy {corner_c[0]} in hashpositions: yes")
                        # if so, is corner C's x a # in that row?
                        if corner_c[1] in hashpositions[corner_c[0]]:
                            d(f"cx {corner_c[1]} in row cy {corner_c[0]} ({hashpositions[corner_c[0]]}): yes")
                            # if so, is corner D's row even a row?
                            if corner_d[0] >= 0 and corner_d[0] < len(hashpositions):
                                d(f"row dy {corner_d[0]} in hashpositions: yes")
                                # if so, is corner D's x in that row?
                                if corner_d[1] in hashpositions[corner_d[0]]:
                                    d(f"dx {corner_d[1]} in row dy {corner_d[0]} ({hashpositions[corner_d[0]]}): yes")
                                    print(f"SQUARE: {[ay,ax]}, {[by,bx]}, {corner_c}, {corner_d}")
                                    squares.append(square_set)
                                    count += 1
                                else:
                                    d(f"dx {corner_d[1]} in row dy {corner_d[0]} ({hashpositions[corner_d[0]]}): no")
                            else:
                                d(f"row dy {corner_d[0]} in hashpositions: no")
                        else:
                            d(f"cx {corner_c[1]} in row cy {corner_c[0]} ({hashpositions[corner_c[0]]}): no")
                    else:
                        d(f"row cy {corner_c[0]} in hashpositions: no")
    print(len(squares))

else:
    hashpositions = [set(idx for (idx, val) in enumerate(row) if val == "#") for row in board]
    for y, row in enumerate(hashpositions):
        for dy, drow in enumerate(hashpositions[y+1:]):
            dy += y + 1
            common = sorted(list(row.intersection(drow)))
            for idx, x in enumerate(common):
                for dx in common[idx+1:]:
                    if dx - x == dy - y:
                        count += 1
    print(count)

