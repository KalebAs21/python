number = [3, 1, 5, 9, 8, 4]
def findMax(arr):
    max_value = arr[0]  # Assume the first element is the maximum
    for num in arr:
        if num > max_value:
            max_value = num  # Update max_value if a larger number is found
    return max_value


 # Call the function with the list of numbers
print("The maximum number is:", findMax(number))  # Print the result