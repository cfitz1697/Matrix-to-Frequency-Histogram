import matplotlib.pyplot as plt
import numpy as np

matrix = [
    [0, 3, 2, 5, 4, 7, 6, 9, 8],
    [3, 0, 1, 2, 3, 4, 5, 6, 7],
    [2, 1, 0, 3, 2, 5, 4, 7, 6],
    [5, 2, 3, 0, 1, 2, 3, 4, 5],
    [4, 3, 2, 1, 0, 3, 2, 5, 4],
    [7, 4, 5, 2, 3, 0, 1, 2, 3],
    [6, 5, 4, 3, 2, 1, 0, 3, 2],
    [9, 6, 7, 4, 5, 2, 3, 0, 1],
    [8, 7, 6, 5, 4, 3, 2, 1, 0]
]

#print(matrix)

all_numbers = []
for row in matrix:
    all_numbers.extend(row)

#print(all_numbers)

plt.figure()
plt.hist(all_numbers, bins=range(11), align='left', rwidth=0.5, color = 'red')
plt.title('matrix histogram')
plt.xlabel('#')
plt.ylabel('freq')
plt.xticks(range(0, 10, 1))
plt.yticks(range(1, 15, 1))

plt.show()
