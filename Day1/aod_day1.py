import bisect

def read_lists(filename):
	list1 = []
	list2 = []
	with open(filename, 'r') as file:
		for line in file:
			value1, value2 = line.split()
			bisect.insort(list1, int(value1))
			bisect.insort(list2, int(value2))

	return list1, list2

filename = 'aoc_day1_input.txt'
sorted_list1, sorted_list2 = read_lists(filename)

sum = 0
similarity_score_sum = 0

for i in range(len(sorted_list1)):
	sum += abs(sorted_list1[i] - sorted_list2[i])

print (sum)

for i in sorted_list1:
	similarity_score = 0
	for j in sorted_list2:
		if j > i:
			break
		elif j == i:
			similarity_score += j

	similarity_score_sum += similarity_score

print (similarity_score_sum)
