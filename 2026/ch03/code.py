import sys
import time
import math
# assuming jotalibrary.py is in the same directory / for the code to work we run the python from the top level directory
sys.path.append(".") 
from jotalibrary import *

## read data

## global variables

with open('ch03/input.txt') as f:
    lines = f.read().splitlines()

## functions

def count_trees_pt1(tree_positions):
    tree_count = 0

    for row in tree_positions.keys():
        for idx, col in enumerate(tree_positions[row]):
            remaining_columns = tree_positions[row][idx+1:] 

            # now try to from squares with these remaining columns
            for topright_col in remaining_columns:
                side_length = topright_col - col

                # check if the bottom left and bottom right corners are trees
                if row+side_length in tree_positions.keys() and col in tree_positions[row+side_length] and topright_col in tree_positions[row+side_length]:
                    tree_count += 1

    return tree_count

def count_trees_pt2(tree_positions, forest_side_length):
    tree_count = 0

    for row in tree_positions.keys():
        for idx, col in enumerate(tree_positions[row]):

            # let's find all the candidate top right vertices that are in the same row or to the right of the current vertex
            candidate_top_right_vertices = []
            for candidate_row in tree_positions.keys():
                # not enough space to form a square
                if candidate_row > row:
                    for candidate_col in tree_positions[candidate_row]:
                        if candidate_col > col:
                            # NOTAJOTA: add here a condition to check if it's possible to form a square that fits the forest's size
                            # (but would it go faster?)
                            candidate_top_right_vertices.append((candidate_row, candidate_col))
                elif candidate_row == row:
                    for candidate_col in tree_positions[candidate_row][idx+1:]:
                        candidate_top_right_vertices.append((candidate_row, candidate_col))

            # ok, now we have the candidate top right vertices, let's check if we can form squares with them
            for topright_row, topright_col in candidate_top_right_vertices:
                deltaH = topright_col - col
                deltaV = topright_row - row

                # check if the bottom left and bottom right corners are trees
                bottom_left = (row + deltaH, col - deltaV)
                bottom_right = (bottom_left[0] + deltaV,  bottom_left[1] + deltaH)

                # print(row, col)
                # print(topright_row, topright_col)
                # print(bottom_left, bottom_right)

                if bottom_left[0] in tree_positions.keys() and \
                   bottom_left[1] in tree_positions[bottom_left[0]] and \
                   bottom_right[0] in tree_positions.keys() and \
                   bottom_right[1] in tree_positions[bottom_right[0]]:
                    tree_count += 1

    return tree_count

## part 1

start_time = time.time()
result = 0

# the keys are the rows, the values are the columns where the trees are located
# this is just data preparation for both parts
tree_positions = {}
for row, line in enumerate(lines):
    for col, char in enumerate(line):
        if char == '#':
            if row not in tree_positions.keys():
                tree_positions[row] = []
            tree_positions[row].append(col)

# print(tree_positions)

result = count_trees_pt1(tree_positions)

print("Result part 1: ", result) # 279
print("--- %s seconds ---" % (time.time() - start_time))

## part 2

start_time = time.time()
result = 0

result = count_trees_pt2(tree_positions, len(lines[0]))

print("Result part 2: ", result) # 1110
print("--- %s seconds ---" % (time.time() - start_time))