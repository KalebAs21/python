
'''
for num in range(1, 50):
  num = int(input('input Number 1 up to 50 '))
  if num % 3 == 0:
    print('Fizz')
    break
  elif num % 5 == 0: 
    print('Buzz')  
    break
  elif num % 3 ==0 and num % 5 == 0:
    print('FizzBuzz')
    break   
  else:
    print('not fizzbuzz')
  
'''
sentence = 'hello World hello python python'
print(sentence)
words = sentence.split()[::-1]
joinWords = ' '.join(words)
print(words)
print(joinWords)

mapingNum = {
  '1': 1,
  '2': 2,
  '3': 3,
  '4': 4
}
inputNum = int(input('Enter a number: '))  # Get the input number
sum_of_digits = 0  # Initialize sum to 0

# Loop through each digit of the number
while inputNum > 0:
    digit = inputNum % 10  # Get the last digit
    sum_of_digits += digit  # Add it to the sum
    inputNum = inputNum // 10  # Remove the last digit

print("Sum of digits:", sum_of_digits)

