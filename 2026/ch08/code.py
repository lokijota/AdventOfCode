import sys
import time
from collections import deque
import copy

# assuming jotalibrary.py is in the same directory / for the code to work we run the python from the top level directory
sys.path.append(".") 
from jotalibrary import *

## read data

with open('ch08/sample.txt') as f:
    lines = f.read().splitlines()

# parse input
seed = lines[0].split(' ')[1]
password_start = int(lines[1].split(': ')[1])
password_len = int(lines[2].split(': ')[1])

## functions

## part 1

start_time = time.time()
result = 0

print("Result part 1: ", result) # 
print("--- %s seconds ---" % (time.time() - start_time))

## part 2

start_time = time.time()
result = 0


print("Result part 2: ", result) #17132,18989
print("--- %s seconds ---" % (time.time() - start_time))
