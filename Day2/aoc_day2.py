def isOnlyIncreasingOrDecreasing(list):
    return all(list[i] < list[i + 1] for i in range(len(list) - 1)) or all(list[i] > list[i + 1] for i in range(len(list) - 1))

def isDifferenceTooHigh(list):
	for i in range(len(list) - 1):
		if (list[i + 1] - list[i] > 3) or (list[i + 1] - list[i] < -3):
			return True

def isSafe(list):
	if not isOnlyIncreasingOrDecreasing(list):
		return False

	if isDifferenceTooHigh(list):
		return False

	return True

def isSafeWithTollerance(list):
	if isSafe(list):
		return True

	for i in range(len(list)):
		sublist = list[:i] + list[i + 1:]
		if isSafe(sublist):
			return True

	return False

safeRaports = 0
safeRaportsWithTollerance = 0

filename = 'aoc_day2_input.txt'
with open(filename, 'r') as file:
	for line in file:
		raport = [int(number) for number in line.split()]
		if isSafe(raport):
			safeRaports += 1
		if isSafeWithTollerance(raport):
			safeRaportsWithTollerance += 1

print (safeRaports)
print (safeRaportsWithTollerance)
