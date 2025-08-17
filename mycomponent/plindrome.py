
def isPlindrome(string):
  reversedString = string.replace(' ', '')[::-1]
  cleanedString = string.replace(' ', '')
  cleanedString = cleanedString.lower()
  return reversedString == cleanedString


string = input('Enter to check if it is plindrome')
if (isPlindrome(string)):
  print('it is plindrome')
else:
  print('it is not plindrome')  