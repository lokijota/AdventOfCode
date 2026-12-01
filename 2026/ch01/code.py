import sys
import time
import math
# assuming jotalibrary.py is in the same directory / for the code to work we run the python from the top level directory
sys.path.append(".") 
from jotalibrary import *

## read data

## global variables

with open('ch01/input.txt') as f:
    lines = f.read().splitlines()

data = lines

## functions

## part 1

start_time = time.time()
result = 0

id_count = { }

for line in lines:
    line = int(line)
    if line in id_count:
        id_count[line] += 1
    else:
        id_count[line] = 1

result = math.prod(sorted(id_count, key=id_count.get, reverse=True)[:3])

print("Result part 1: ", result) # 99912526
print("--- %s seconds ---" % (time.time() - start_time))

## part 2

start_time = time.time()
result = 0

result = math.prod(sorted(id_count, key=id_count.get, reverse=True)[-3:])

print("Result part 2: ", result) # 544753692
print("--- %s seconds ---" % (time.time() - start_time))