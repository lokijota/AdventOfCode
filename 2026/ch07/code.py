import sys
import time
from collections import deque
import copy
from PIL import Image, ImageDraw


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

# doesn't copy the tuples but that's not a problem, I just need the references to them
instructions_backup = copy.deepcopy(instructions)

## functions

## part 1

start_time = time.time()
result = 0

def Solver(instructions, start_location):
    """ This changes the original dictionary, replacing formulas with 'at' commands """
    instruction_queue = deque([start_location])
    aux_solved = []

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

                aux_solved.append(location)

        elif command[0] == "from":
            if instructions[command[1]][0] != "at":
                instruction_queue.append(command[1])
            else:
                c1 = command[2] + instructions[command[1]][1]
                c2 = command[3] + instructions[command[1]][2]
                instructions[location] = ("at", c1, c2)
                instruction_queue.pop()
                aux_solved.append(location)
        
        else: # at
            instruction_queue.pop()
            aux_solved.append(location)
    
    return instructions[start_location], aux_solved

output, aux_solved = Solver(instructions, "SHOVEL")
result = "{0},{1}".format(output[1],output[2])

print("Result part 1: ", result) # 12663,19080
print("--- %s seconds ---" % (time.time() - start_time))

## part 2

start_time = time.time()
result = 0

# Ok, after trying a system of linear equations, and generating images, reddit says it's the first. So what am I
# doing wrong, and why can't it find the solution? it's obvious: when I read the instructions originally, if there's
# two formulas of the type A = ..., I only keep the second. So I'm losing formulas, essentially. And that's why
# I couldn't find the value for X...
# Now this solution unfortunately is not v fast, about 1.5 minutes

from sympy import Symbol, Eq, solve, linsolve, nsimplify

# re-read from the source data set but don't overwrite values
symbols = dict()
equations = []

for line in lines:
    parts = line.split(" is ")
    target = parts[0]

    if target+'x' not in symbols:
        symbols[target+"x"] = Symbol(target+"x")
        symbols[target+"y"] = Symbol(target+"y")

    if parts[1].startswith("at"):
        # A is at 10606,13707
        parts[1] = parts[1].replace("at ", "")
        operands = [int(x) for x in parts[1].split(",")]

        eqx = Eq(symbols[target+"x"]-operands[0], 0)
        eqy = Eq(symbols[target+"y"]-operands[1], 0)
        equations.append(eqx)
        equations.append(eqy)
        # print(line, ' | ', eqx, ' , ', eqy)
    elif " from " in parts[1]:
        # B is +17,-161 from A
        operands = parts[1].split(" from ")
        coords = [int(x) for x in operands[0].split(",")]

        from_var_name = operands[1]
        if from_var_name+'x' not in symbols:
            symbols[from_var_name+"x"] = Symbol(from_var_name+"x")
            symbols[from_var_name+"y"] = Symbol(from_var_name+"y") 

        eqx = Eq(symbols[target+"x"] -symbols[from_var_name+"x"]-coords[0], 0)
        eqy = Eq(symbols[target+"y"] -symbols[from_var_name+"y"]-coords[1], 0)
        equations.append(eqx)
        equations.append(eqy)
        # print(line, ' | ', eqx, ' , ', eqy)
    else:
        # SHOVEL is between F and C
        parts[1] = parts[1].replace("between ", "")
        operands = parts[1].split(" and ")

        if operands[0]+'x' not in symbols:
            symbols[operands[0]+"x"] = Symbol(operands[0]+"x")
            symbols[operands[0]+"y"] = Symbol(operands[0]+"y")

        if operands[1]+'x' not in symbols:
            symbols[operands[1]+"x"] = Symbol(operands[1]+"x")
            symbols[operands[1]+"y"] = Symbol(operands[1]+"y")

        eqx = Eq(symbols[target+"x"]-(symbols[operands[0]+"x"] + symbols[operands[1]+"x"])/2, 0)
        eqy = Eq(symbols[target+"y"]-(symbols[operands[0]+"y"] + symbols[operands[1]+"y"])/2, 0)
        equations.append(eqx)
        equations.append(eqy)
        # print(line, ' | ', eqx, ' , ', eqy)

print(f"Trying to solve linear system of equations: nEquations = {len(equations)}, nSymbols={len(symbols)}")
# clean_equations = [nsimplify(eq) for eq in equations]

# from sympy import linear_eq_to_matrix
# A, b = linear_eq_to_matrix(equations, symbols)
# sol = A.gauss_jordan_solve(b) # ValueError: Linear system has no solution - This doesn't work, maybe because of var substitutions being needed
# print(sol)
# print("finished gauss jordan")

# I expected to only need to pass the symbols for Xx and Xy, but it doesn't do variable substitution in that
# case. It does work if I simply pass all the symbols. For some it gives me coordinates, for others,
# the best formulas it could find.
sols = solve(equations, symbols, dict=True) # list of dict giving solutions

result = "{0},{1}".format(sols[0][symbols['Xx']], sols[0][symbols['Xy']])
result_SHOVEL = "{0},{1}".format(sols[0][symbols['SHOVELx']],sols[0][symbols['SHOVELy']])


print("Result part 2: ", result) #17132,18989
print("--- %s seconds ---" % (time.time() - start_time))

print(f"... and using the methd of part 2 for part 1 too: {result_SHOVEL}")