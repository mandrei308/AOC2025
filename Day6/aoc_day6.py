# Description: Advent of Code - Day 6 - Guard Gallivant
import tracemalloc
import time

tracemalloc.start()
start_time = time.process_time_ns()

GRID_ROWS, GRID_COLS = 0, 0
row_neighbour = [-1, 0, 1, 0]
col_neighbour = [0, 1, 0, -1]

def is_valid_position(position):
    return not (position[0] < 0 or position[0] >= GRID_ROWS or position[1] < 0 or position[1] >= GRID_COLS)

def parse_grid(filename):
    global GRID_ROWS, GRID_COLS
    obstacles = []
    with open(filename, 'r') as file:
        for line in file:
            row = list(line.strip())
            for i in range(len(row)):
                if row[i] == '^':
                    start_position = (GRID_ROWS, i)
                elif row[i] == '#':
                    obstacles.append((GRID_ROWS, i))
            GRID_ROWS += 1
            GRID_COLS = len(row)

    return start_position, obstacles

def walk(position, obstacles):
    path = []
    visited_states = set()
    direction = 0

    while is_valid_position(position):
        state = (position, direction)
        if state in visited_states:
            break
        visited_states.add(state)
        path.append(position)

        next_position = (position[0] + row_neighbour[direction], position[1] + col_neighbour[direction])
        if next_position in obstacles:
            direction = (direction + 1) % 4
        else:
            position = next_position

    return path

def creates_loop(start, obstacles):
    position = start
    visited_states = set()
    direction = 0

    while is_valid_position(position):
        state = (position, direction)
        if state in visited_states:
            return True
        visited_states.add(state)

        next_position = (position[0] + row_neighbour[direction], position[1] + col_neighbour[direction])
        if next_position in obstacles:
            direction = (direction + 1) % 4
        else:
            position = next_position

    return False

def count_loop_positions_optimized(start, obstacles):
    path = walk(start, obstacles)
    loop_positions = set()

    for pos in path:
        if pos != start and pos not in obstacles:
            new_obstacles = set(obstacles) | {pos}
            if creates_loop(start, new_obstacles):
                loop_positions.add(pos)

    return len(loop_positions)



start, obstacles = parse_grid('aoc_day6_input.txt')

print (len(set(walk(start, obstacles))))
print (count_loop_positions_optimized(start, obstacles))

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
