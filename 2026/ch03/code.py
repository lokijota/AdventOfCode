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

def count_trees(tree_positions):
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

## part 1

start_time = time.time()
result = 0

# the keys are the rows, the values are the columns where the trees are located
tree_positions = {}
for row, line in enumerate(lines):
    for col, char in enumerate(line):
        if char == '#':
            if row not in tree_positions.keys():
                tree_positions[row] = []
            tree_positions[row].append(col)

# print(tree_positions)

result = count_trees(tree_positions)

print("Result part 1: ", result) # 
print("--- %s seconds ---" % (time.time() - start_time))

## part 2

start_time = time.time()
result = 0


print("Result part 2: ", result) #  
print("--- %s seconds ---" % (time.time() - start_time))