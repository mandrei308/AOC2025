import tracemalloc
import time

tracemalloc.start()
start_time = time.process_time_ns()

def is_correct_order(update):
    reversed_update = update[::-1]
    last_page = reversed_update[0]

    pages = [last_page]

    for page in reversed_update[1:]:
        if page in rules:
            if set(pages).issubset(set(rules[page])):
                pages.append(page)
            else:
                break
        else:
            break

    return len(pages) == len(reversed_update)

def fix_order(update):
    for i in range(len(update) - 1):
        if update[i] in rules:
            if set(update[i + 1:]).issubset(set(rules[update[i]])):
                continue
            else:
                for j in range(i + 1, len(update)):
                    if update[j] in rules:
                        if set(update[j + 1:]).issubset(set(rules[update[j]])):
                            update[i], update[j] = update[j], update[i]
                            break
        else:
            for j in range(i + 1, len(update)):
                if update[j] in rules:
                    if set(update[j + 1:]).issubset(set(rules[update[j]])):
                        update[i], update[j] = update[j], update[i]
                        break

rules = {}
updates = []

sum_correct = 0
sum_corrected = 0

isSecondSection = False
filename = 'aoc_day5_input.txt'
with open(filename, 'r') as file:
    for line in file:
        if line == '\n':
            isSecondSection = True
            continue

        if not isSecondSection:
            rule = line.split('|')
            if int(rule[0]) not in rules:
                rules[int(rule[0])] = []
            rules[int(rule[0])].append(int(rule[1].strip()))
        else:
            update = [int(page) for page in line.split(',')]
            if is_correct_order(update):
                sum_correct += update[len(update) // 2]
            else:
                fix_order(update)
                sum_corrected += update[len(update) // 2]

print (sum_correct)
print (sum_corrected)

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
tracemalloc.stop()
