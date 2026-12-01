import sys
import time
# assuming jotalibrary.py is in the same directory / for the code to work we run the python from the top level directory
sys.path.append(".") 
from jotalibrary import *

## read data

## global variables

with open('ch01/input.txt') as f:
    lines = f.read().splitlines()

data = lines

print(data)
## functions

## part 1

start_time = time.time()
result = 0

result = 123

print("Result part 1: ", result) # 962
print("--- %s seconds ---" % (time.time() - start_time))

## part 2

start_time = time.time()
result = 0



result = 456

print("Result part 2: ", result) # 5782
print("--- %s seconds ---" % (time.time() - start_time))