# Description: Advent of Code Day 7 - Bridge Repair

import tracemalloc
import time

tracemalloc.start()
start_time = time.process_time_ns()

def check(total, numbers):
    if len(numbers) == 1:
        return total == numbers[0]

    if total % numbers[-1] == 0 and check (total // numbers[-1], numbers[:-1]):
            return True
    if total - numbers[-1] >= 0 and check(total - numbers[-1], numbers[:-1]):
            return True

    # if part 2
    total_string, number_string = str(total), str(numbers[-1])
    if len(total_string) > len(number_string):
        if total_string[-len(number_string):] == number_string and check(int(total_string[:-len(number_string)]), numbers[:-1]):
            return True

    return False

def parse_components(filename):
    sum = 0
    with open(filename, 'r') as file:
        for line in file:
            row = line.split(':')
            left, right = int(row[0]), [int(number) for number in row[1].split()]
            if check(left, right):
                sum += left

    return sum

print (parse_components('aoc_day7_input.txt'))

# print time in miliseconds
print(f"Program executed in {time.process_time_ns() - start_time}ns")
# time in microseconds
print(f"Program executed in {(time.process_time_ns() - start_time) / 10**3}µs")
# time in miliseconds
print(f"Program executed in {(time.process_time_ns() - start_time) / 10**6}ms")
# time in seconds
print(f"Program executed in {(time.process_time_ns() - start_time) / 10**9}s")

current, peak = tracemalloc.get_traced_memory()
# print memeoty in kb
print(f"Current memory usage is {current / 10**3}KB")
print(f"Peak memory usage is {peak / 10**3}KB")
tracemalloc.stop()
