import sys
import time
import math
# assuming jotalibrary.py is in the same directory / for the code to work we run the python from the top level directory
sys.path.append(".") 
from jotalibrary import *

## read data

## global variables

with open('ch02/input.txt') as f:
    lines = f.read().splitlines()

data = lines[0]

## functions

## part 1

start_time = time.time()
result = 0

# red (r), orange (o), yellow (y), green (g), blue (b), and violet (v)

distances = {}

values = ['r', 'o', 'y', 'g', 'b', 'v']

# build a distance table, which makes the rest easy&fast
double_values = values + values

for start in values:
    for end in values:
        if start == end:
            distances[(start, end)] = 6
        else:
            start_index = double_values.index(start)
            end_index = double_values.index(end, start_index + 1)
            distance = end_index - start_index
            distances[(start, end)] = distance

# now calculate the total distance for the given path
def calculate_distance(path):
    total_distance = 0
    current_waypoint = 'r'
    for next_waypoint in path:
        total_distance += distances[(current_waypoint, next_waypoint)]
        current_waypoint = next_waypoint
    return total_distance

result = calculate_distance(data)

print("Result part 1: ", result) # 3969
print("--- %s seconds ---" % (time.time() - start_time))

## part 2

start_time = time.time()
result = 0

# oh well. I was hoping the previous data structure would help here.
# the below is not a pretty solution, but it works and it's super fast.

# red (r), orange (o), yellow (y), green (g), blue (b), and violet (v)
int_waypoints = data.replace('r', '6')
int_waypoints = int_waypoints.replace('o', '1')
int_waypoints = int_waypoints.replace('y', '2')
int_waypoints = int_waypoints.replace('g', '3')
int_waypoints = int_waypoints.replace('b', '4')
int_waypoints = int_waypoints.replace('v', '5')

# print(data)
# print(int_waypoints)
int_waypoints = sorted(int_waypoints, reverse=True) 
int_waypoints = ''.join(int_waypoints)
# print(int_waypoints)

int_waypoints = int_waypoints.replace('6', 'r')
int_waypoints = int_waypoints.replace('1', 'o')
int_waypoints = int_waypoints.replace('2', 'y')
int_waypoints = int_waypoints.replace('3', 'g')
int_waypoints = int_waypoints.replace('4', 'b')
int_waypoints = int_waypoints.replace('5', 'v')

# print(int_waypoints)

result = calculate_distance(int_waypoints)

print("Result part 2: ", result) # 6463 
print("--- %s seconds ---" % (time.time() - start_time))