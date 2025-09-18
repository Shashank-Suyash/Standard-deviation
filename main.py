import csv
import math

# open the CSV file
f = open("data.csv")
reader = csv.reader(f)
data_list = list(reader)

# remove header
data_list.pop(0)

# make a new list for numbers
numbers = []
for row in data_list:
    numbers.append(int(row[0]))

# find the mean
total = 0
for num in numbers:
    total += num
mean_value = total / len(numbers)

print("Mean of the data is:", mean_value)

# find the variance
squared_diff = []
for num in numbers:
    diff = num - mean_value
    diff = diff * diff
    squared_diff.append(diff)

sum_squared = 0
for val in squared_diff:
    sum_squared += val

variance = sum_squared / (len(numbers) - 1)

# standard deviation
std_dev = math.sqrt(variance)
print("Standard Deviation of the data is:", std_dev)

f.close()
