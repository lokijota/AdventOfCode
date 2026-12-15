import sys
import time
from collections import deque 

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

instruction_queue = deque(["SHOVEL"])

while len(instruction_queue) > 0:
    location = instruction_queue[-1] # end of queue
    command = instructions[location]

    if command[0] == "between":
        if instructions[command[1]][0] != "at":
            instruction_queue.append(command[1])
        if instructions[command[2]][0] != "at":
            instruction_queue.append(command[2])

        if instructions[command[1]][0] == "at" and instructions[command[2]][0] == "at":
            c1 = (instructions[command[1]][1] + instructions[command[2]][1]) // 2
            c2 = (instructions[command[1]][2] + instructions[command[2]][2]) // 2
            instructions[location] = ("at", c1, c2)
            instruction_queue.pop()

    elif command[0] == "from":
        if instructions[command[1]][0] != "at":
            instruction_queue.append(command[1])
        else:
            c1 = command[2] + instructions[command[1]][1]
            c2 = command[3] + instructions[command[1]][2]
            instructions[location] = ("at", c1, c2)
            instruction_queue.pop()
    
    else: # at
        instruction_queue.pop()


result = "{0},{1}".format(instructions["SHOVEL"][1],instructions["SHOVEL"][2])

print("Result part 1: ", result) # 12663,19080
print("--- %s seconds ---" % (time.time() - start_time))

## part 2

start_time = time.time()
result = 0

print("Result part 2: ", result)
print("--- %s seconds ---" % (time.time() - start_time))