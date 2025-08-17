def find_max():
  numbers = [2, 5, 4, 6, 16, 9]
  max = numbers[0]
  for number in numbers:
    if number > max:
      max = number
  return max;


print(find_max())  