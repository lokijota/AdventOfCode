import sys
import time
import math
# assuming jotalibrary.py is in the same directory / for the code to work we run the python from the top level directory
sys.path.append(".") 
from jotalibrary import *

## read data

## global variables

with open('ch04/sample.txt') as f:
    lines = f.read().splitlines()

## functions

## part 1

start_time = time.time()
result = 0

print("Result part 1: ", result) # 
print("--- %s seconds ---" % (time.time() - start_time))

## part 2

start_time = time.time()
result = 0

print("Result part 2: ", result) # 
print("--- %s seconds ---" % (time.time() - start_time))