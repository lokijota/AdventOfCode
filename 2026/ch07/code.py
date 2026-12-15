import sys
import time
# assuming jotalibrary.py is in the same directory / for the code to work we run the python from the top level directory
sys.path.append(".") 
from jotalibrary import *

## read data

## global variables

with open('ch07/input.txt') as f:
    lines = f.read().splitlines()

# parse input
instructions = dict()
for line in lines:
    parts = line.split(" is ")

    if parts[1].startswith("at"):
        # A is at 10606,13707
        parts[1] = parts[1].replace("at ", "")
        operands = [int(x) for x in parts[1].split(",")]
        command = ("at", *operands)
        instructions[parts[0]] = command
    elif " from " in parts[1]:
        # B is +17,-161 from A
        operands = parts[1].split(" from ")
        coords = [int(x) for x in operands[0].split(",")]
        command = ("from", operands[1], *coords)
        instructions[parts[0]] = command
    else:
        # SHOVEL is between F and C
        parts[1] = parts[1].replace("between ", "")
        operands = parts[1].split(" and ")
        command = ("between", *operands)
        instructions[parts[0]] = command

## functions

## part 1

start_time = time.time()
result = 0

print("Result part 1: ", result) # 
print("--- %s seconds ---" % (time.time() - start_time))

## part 2

start_time = time.time()
result = 0

print("Result part 2: ", result)
print("--- %s seconds ---" % (time.time() - start_time))