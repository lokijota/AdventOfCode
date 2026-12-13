import sys
import time
# assuming jotalibrary.py is in the same directory / for the code to work we run the python from the top level directory
sys.path.append(".") 
from jotalibrary import *

## read data

## global variables

with open('ch06/input.txt') as f:
    lines = f.read().splitlines()

## functions

## part 1

start_time = time.time()
result = 0

"""
Insight: looking at the data, sample.txt is a square. If I look at the data on input.txt, we have 1681 records, equal to 41^2.
And considering we have 4 elements with 2 connections (the corners of the square) and 156 with 3 connections (the sides minus the corners), 
156/4 = 39, plus the corners that's 41 - also supporting the view that this is a square.
So what we have in both data sets is a square with all positions filled, with no "rough edges".
"""

counts = {}

# Fill in an hash table saying, for which position, where it's connected to
for line in lines:
    part1 = line.split('-')
    origin = int(part1[0])
    destinations = part1[1].split(',')

    counts.setdefault(origin, []).extend([int(x) for x in destinations]) # could also have used https://www.geeksforgeeks.org/python/defaultdict-in-python/

    for it in destinations:
        counts.setdefault(int(it), []).append(origin)

# find a corner
corners = []
for c in counts.keys():
    if len(counts[c]) == 2:
        print(f"Found corner: {c} - connected to: {counts[c]}")
        corners.append(c)
    
top_row = []

top_row.append(corners[0])
next_coord = counts[corners[0]][0] # arbitrarily pick one and stipulate that it goes to the right / it is connected to 3
top_row.append(next_coord)

# now fill in the "top" row
while next_coord != -1:
    for connection in counts[next_coord]:
        if connection not in top_row:
            if len(counts[connection]) == 3:
                # we're at an edge
                top_row.append(connection)
                next_coord = connection
                break
            elif len(counts[connection]) == 2:
                # we got to the right corner
                top_row.append(connection)
                # real_coords.append([(set(counts[connection]) - set([real_coords[row][-2]])).pop()])
                next_coord = -1
                break

print(f"Top row: {top_row}")

# the coordinate we want to find is (target_coord_rowcol, target_coord_rowcol) - the center of the square
target_coord_rowcol = len(top_row) // 2

# and now go straight down vertically from the central
vertical_central_column = [top_row[target_coord_rowcol]]
adjacent = top_row[target_coord_rowcol-1:target_coord_rowcol+2]

current_row = 0
while current_row != target_coord_rowcol:
    # print("------------")
    # print(f"Current row: {current_row}, target row: {target_coord_rowcol}")
    # print(f"Vertical column: {vertical_central_column}")
    # print(f"Adjacent:{adjacent} ")
    current_element = vertical_central_column[current_row]    

    # print(f"Current element: {current_element} --> {counts[current_element]}")

    if len(counts[current_element]) == 4: # we're inside the square  
        new_adjacent = []
        next_vertical_element = -1
        for connection in counts[current_element]:
            if connection == vertical_central_column[-2]:
                # print(f"  ... skipping {connection} as it's already in the column")
                # skip the element above
                continue 
            elif len(list(set(counts[connection]).intersection(adjacent)))>0 and connection not in vertical_central_column:
                # print(f"  ... adding as adjacent: {connection} ")
                new_adjacent.append(connection) # it's not this one, as it's connected to adjacent of the prev line
            else:
                # print(f"  ... adding as adjacent: {connection} and setting new vertical element: ")
                new_adjacent.append(current_element)

                # print(f"  ... next_vertical_element will be: {connection}")
                next_vertical_element = connection
        
        print(f"Adding to the vertical column: {next_vertical_element}")
        vertical_central_column.append(next_vertical_element)
        current_row += 1
        adjacent = new_adjacent

    else: # ... == 3, we're at the edge, so we have to look for a connection that has 4 connections, and 
        # that'll be the next node to process
        # print("we're in the else! should be here only once!")
        for connection in counts[current_element]:
            if len(counts[connection]) == 4:
                vertical_central_column.append(connection)
                current_row += 1

# print(vertical_central_column)
result = vertical_central_column[-1]

# print(target_coord_rowcol, top_row)
adjacent = None

print("Result part 1: ", result) # 972
print("--- %s seconds ---" % (time.time() - start_time))

## part 2

start_time = time.time()
result = 0

# part 2.1 -- find the coordinates of 1, 2, 3 and 2026

## for this it helps that we already have the top row calculated, we can start at row 2

row = 1
coordinate_map = [top_row]

prev_row = top_row

while row < len(top_row):

    prev_row_set = set(prev_row)

    # left_edge_element = set(counts[prev_row[0]]) - prev_row_set
    # left_edge_element = left_edge_element.pop()

    left_edge_element = [item for item in counts[prev_row[0]] if item not in [coordinate_map[row-2][0], prev_row[1]]][0]

    left_edge_connections = counts[left_edge_element]
    left_edge_connections = list(set(left_edge_connections) - {prev_row[0]})

    col = 0
    current_row = [left_edge_element]
    next_row = []

    # so when we get here, one element is to the right, the other is below
    # to know which is which, we have to "peek ahead"

    if len(counts[left_edge_connections[0]]) <= 3: # it's the edge
        next_row.append(left_edge_connections[0])
        current_row.append(left_edge_connections[1])
    else: # it's the element to the right
        next_row.append(left_edge_connections[1])
        current_row.append(left_edge_connections[0])

    # now let's the process the elements that are not on the edge
    while col < len(top_row)-2:
        col += 1

        adjacents = counts[current_row[-1]]
        adjacents = [item for item in counts[current_row[-1]] if item not in [prev_row[col], current_row[-2]]]

        if prev_row[col+1] in counts[adjacents[0]]:
            current_row.append(adjacents[0])
            next_row.append(adjacents[1])
        else:
            current_row.append(adjacents[1])
            next_row.append(adjacents[0])

    # we're still missing the right-most element of the next row
    for right_edge_candidate in counts[next_row[-1]]:
        if len(counts[right_edge_candidate]) <= 3:
            next_row.append(right_edge_candidate)
            break


    coordinate_map.append(current_row)
    coordinate_map.append(next_row)
    row += 2

    prev_row = next_row


# for p in prev_row:
#     print(len(counts[p]))

# part 2.2 -- find the flips and rotations
for idr, row in enumerate(coordinate_map):
    for idc, value in enumerate(row):
        if value in [1, 2, 3, 2026]:
            print(f"{value} is at ({idr},{idc})")


print("Result part 2: ", result) # 
print("--- %s seconds ---" % (time.time() - start_time))