student = {
    "name": "Alice",
    "age": 21,
    "course": "CS"
}

print(student["name"])     # Output: Alice
student["age"] = 22        # Update
student["grade"] = "A"     # Add new key-value pair
print(student)
student.keys()     # Get all keys
student.values()   # Get all values

print(student.items())   # Get all key-value pairs
