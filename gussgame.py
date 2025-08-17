secret = 9
coutGuess = 1
guessLimit = 3

while coutGuess <= guessLimit:
  coutGuess += 1
  guess = int(input('guess > '))
  if guess == secret:
    print('you win')
    break
  if guess != secret:
    print('try again')  
  
