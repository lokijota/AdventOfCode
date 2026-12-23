import sys
import time
from collections import deque
import copy

# assuming jotalibrary.py is in the same directory / for the code to work we run the python from the top level directory
sys.path.append(".") 
from jotalibrary import *

## read data

with open('ch08/input.txt') as f:
    lines = f.read().splitlines()

# parse input
seed = lines[0].split(' ')[1]
password_start = int(lines[1].split(': ')[1])
password_len = int(lines[2].split(': ')[1])

## functions

## part 1

start_time = time.time()
result = 0

the_password = [x for x in seed]
N = 1

while len(the_password) < password_start + password_len:
    sub_password = the_password[N-1:2*N-1]
    sub_password.reverse()
    the_password += sub_password

    # print(''.join(the_password))
    N += 1

result = ''.join(the_password[password_start-1:password_start-1+password_len])
print("Result part 1: ", result) # gngnvpfmrjnvgjpf
print("--- %s seconds ---" % (time.time() - start_time))

## part 2

start_time = time.time()
result = 0


print("Result part 2: ", result) #
print("--- %s seconds ---" % (time.time() - start_time))
