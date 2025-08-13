import re

def getMultiplications(line):
	totalLine = 0

	multiplications = re.findall(patternMultiplication, line)

	for multiplication in multiplications:
		a, b = int(multiplication[0]), int(multiplication[1])
		totalLine += (a * b)

	return totalLine

def getMultiplicationSubstring(list_do, list_dont, max_len):
	pairs = []
	start = 0
	for dont in list_dont:
		if (dont < start):
			continue
		pairs.append((start, dont))
		start = next((do for do in list_do if do > dont), max_len)

	if start > list_dont[-1]:
		pairs.append((start, max_len))

	return pairs

patternMultiplication = r"mul\((\d+),(\d+)\)"
patternDos = r"(do|don't)\(\)"

sum = 0
sumSubstrings = 0

inputString = ''

filename = 'aoc_day3_input.txt'
with open(filename, 'r') as file:
	for line in file:
		sum += getMultiplications(line)
		inputString += line

print (sum)

do = []
dont = []

matches = list(re.finditer(patternDos, inputString))
if matches:
	for match in matches:
		start_index = match.span()[0]

		if match.group() == 'do()':
			do.append(start_index)
		else:
			dont.append(start_index)

pairs = getMultiplicationSubstring(do, dont, len(inputString))


for a, b in pairs:
	sumSubstrings += getMultiplications(inputString[a:b])

print (sumSubstrings)
