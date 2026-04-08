def find_second_largest(arr):
    if len(arr) < 2:
        return "Invalid Input"

    largest = second_largest = -float('inf')

    for num in arr:
        if num > largest:
            second_largest = largest
            largest = num
        elif num > second_largest and num != largest:
            second_largest = num

    return second_largest if second_largest != -float('inf') else "No Second Largest"

# Handling TCS style input (space separated)
user_input = input("Enter numbers separated by space: ")
nums = [int(i) for i in user_input.split()]

print("Second Largest:", find_second_largest(nums))