import time

start = time.process_time()

word_counter = 0
word_counter_2 = 0
paths = []

def isValidCell(row, col, prev_row, prev_col):
	return (row >= 0) and (row < MATRIX_ROWS) and (col >= 0) and (col < MATRIX_COLS) and not (row == prev_row and col == prev_col)

def matrix_search(matrix, row, col, prev_row, prev_col, word, path, index, last_word_char, direction):
	global word_counter
	if index > last_word_char or matrix[row][col] != word[index]:
		return False

	path += word[index] + "(" + str(row) + ", " + str(col) + ") "
	paths.append((row, col))

	if (index == last_word_char):
		word_counter += 1
		return

	if isValidCell(row + row_neighbour[direction], col + col_neighbour[direction], prev_row, prev_col):
		matrix_search(matrix, row + row_neighbour[direction], col + col_neighbour[direction], row, col, word, path, index + 1, last_word_char, direction)

def find_word(matrix, word, last_word_char):
	for i in range(MATRIX_ROWS):
		for j in range(MATRIX_COLS):
			if matrix[i][j] == word[0]:
				for k in range(8):
					matrix_search(matrix, i, j, -1, -1, word, "", 0, last_word_char, k)

def find_word_2(matrix, word):
	global word_counter_2
	for i in range(1, MATRIX_ROWS - 1):
		for j in range(1, MATRIX_COLS - 1):
			if matrix[i][j] == word[1]:
				if ((matrix[i - 1][j - 1] == 'M' and matrix[i + 1][j + 1] == 'S') or (matrix[i - 1][j - 1] == 'S' and matrix[i + 1][j + 1] == 'M')) and ((matrix[i - 1][j + 1] == 'M' and matrix[i + 1][j - 1] == 'S') or (matrix[i - 1][j + 1] == 'S' and matrix[i + 1][j - 1] == 'M')):
					word_counter_2 += 1

row_neighbour = [-1, -1, -1, 0, 0, 1, 1, 1]
col_neighbour = [-1, 0, 1, -1, 1, -1, 0, 1]

word = list("XMAS")
word_2 = list("MAS")

matrix = []
MATRIX_ROWS = 0
MATRIX_COLS = 0

filename = 'aoc_day4_input.txt'
with open(filename, 'r') as file:
	for line in file.readlines():
		MATRIX_ROWS += 1
		row = list(line.strip())
		MATRIX_COLS = len(row)
		matrix.append(row)

find_word(matrix, word, len(word) - 1)
find_word_2(matrix, word_2)

print (word_counter)
print (word_counter_2)

print ((time.process_time() - start) * 1000, "ms")
