arr = [10, 20, 10, 30, 20, 10]
frequency = {}

for item in arr:
    if item in frequency:
        frequency[item] += 1
    else:
        frequency[item] = 1

print("Frequency of elements:", frequency)
# Output: {10: 3, 20: 2, 30: 1}