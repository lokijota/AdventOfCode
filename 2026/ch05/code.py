import sys
import time
from textwrap import wrap
# assuming jotalibrary.py is in the same directory / for the code to work we run the python from the top level directory
sys.path.append(".") 
from jotalibrary import *

## read data

## global variables

with open('ch05/input.txt') as f:
    lines = f.read().splitlines()

instructions = lines[0].replace('[', '').replace(']', '').split(' ')
## functions

## part 1

start_time = time.time()
result = 0

def parse_buttons(instructions):
    """
    Parse the instructions and return a list of functions that represent the buttons.
    Note that this is not fully generic, but it works for the inputs we have in the problem statement.
    """
    buttons = []
    for instruction in instructions:
        if len(instruction) == 1:
            buttons.append((lambda x, param: int(str(x)+param), instruction))
        elif instruction.startswith('*'):
            buttons.append((lambda x, param: x*int(param[1:]), instruction))
        elif instruction.startswith('/'):
            buttons.append((lambda x, param: x//int(param[1:]), instruction))
        elif instruction.startswith('o'): # octal
            buttons.append((lambda x, param: int(oct(x).replace('0o','')), None))
        elif instruction.startswith('b'): # backspace
            buttons.append((lambda x, param: int(str(x)[:-1]) if len(str(x)) > 1 else 0, None))
        elif '->' in instruction: # replace value a->b
            source_digit = instruction.split('->')[0]
            target_digit = instruction.split('->')[1]
            buttons.append((lambda x, param: int(str(x).replace(param[0], param[1])), (source_digit, target_digit)))
    return buttons

buttons = parse_buttons(instructions)

numbers = set([0])
numbers_of_this_press = set()

for _ in range(3):
    for number in numbers:
        for button in buttons:
            # print(button)
            numbers_of_this_press.add(button[0](number, button[1]))
    numbers.update(numbers_of_this_press)
    numbers_of_this_press = set()
    print(numbers)

result = sum(numbers)

print("Result part 1: ", result) # 17816 and is ultra fast!
print("--- %s seconds ---" % (time.time() - start_time))

## part 2

start_time = time.time()
result = 0

while True:
    for number in numbers:
        for button in buttons:
            button_press_result = button[0](number, button[1])
            if button_press_result < 10000:
                numbers_of_this_press.add(button_press_result)
    
    len_numbers = len(numbers)
    numbers.update(numbers_of_this_press)
    if len(numbers) == len_numbers:
        break

    numbers_of_this_press = set()
    print(len(numbers), sum(numbers))

result = sum(numbers)

print("Result part 2: ", result) # 39998223
print("--- %s seconds ---" % (time.time() - start_time))