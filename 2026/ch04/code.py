import sys
import time
from textwrap import wrap
# assuming jotalibrary.py is in the same directory / for the code to work we run the python from the top level directory
sys.path.append(".") 
from jotalibrary import *

## read data

## global variables

with open('ch04/input.txt') as f:
    lines = f.read().splitlines()

## functions

def match(str1, str2):

    str2 = str2.ljust(len(str1), '?') # this is probably adding quite a bit of overhead in the 2nd part of the problem
    new_str1 = ''

    for idx, char in enumerate(str1):
        if str2[idx] != '?' and str1[idx] != '?' and str2[idx] != char:
            return False, str1
        else:
            if str1[idx] == '?':
                new_str1 += str2[idx]
            else:
                new_str1 += str1[idx]

    return True, new_str1

## part 1

start_time = time.time()
result = 0

# red (r), orange (o), yellow (y), green (g), blue (b), and violet (v).
colours = ['r', 'o', 'y', 'g', 'b', 'v']

for line in lines:
    countQM = line.count('?')
    if countQM >= len(line)-1:
        # print(line, 1)
        result += 1
    else:
        distinct_chars = ''.join(set(line))
        distinct_chars = distinct_chars.replace('?', '')
        min_block = len(distinct_chars)
        max_block = len(line.rstrip('?'))

        for block_size in range(min_block, max_block+1):
            blocks = wrap(line, block_size)

            is_match = True
            match_block = blocks[0]
            for block in blocks[1:]:
                block_match, match_block = match(match_block, block)
                if not block_match:
                    is_match = False
                    break

            if is_match:
                result += block_size
                break
            
        # print(f"{line}, TBD: {min_block} - {max_block}, found block size: {block_size}")

print("Result part 1: ", result) # 8005
print("--- %s seconds ---" % (time.time() - start_time))

## part 2

start_time = time.time()
result = 0

line = ''.join(lines)

# same code as above, but now we have a single line to process, so we can just break when we find the first match
# should have put it in a function, but oh well

min_block = 6
max_block = len(line.rstrip('?'))

for block_size in range(min_block, max_block+1):
    blocks = wrap(line, block_size)

    is_match = True
    match_block = blocks[0]
    for block in blocks[1:]:
        is_block_match, match_block = match(match_block, block)
        if not is_block_match:
            is_match = False
            break

    if is_match:
        result += block_size
        print(match_block)
        break

# print(f"{line}, range: {min_block} - {max_block}, found block size: {block_size}")


print("Result part 2: ", result) # 1965, runs in 2.5 seconds
print("--- %s seconds ---" % (time.time() - start_time))