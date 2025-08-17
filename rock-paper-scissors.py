import random


randomNumber = random.random()
def computerMove():
  if 0 < randomNumber <= 1/3:
    computerMove = 'rock'
  if 1/3 < randomNumber <= 2/3:
    computerMove = 'paper'
  if 2/3 < randomNumber <= 1:
    computerMove = 'scissors'
  return computerMove;    

def playerMove(pickPlayerMove):
  pickComputerMove = computerMove()
  if(pickPlayerMove == 'rock' and pickComputerMove == 'rock' 
     or pickPlayerMove == 'rock' and pickComputerMove == 'rock'
     or pickPlayerMove == 'scissors' and pickComputerMove == 'scissors'):
      result = 'you ties'
  elif (pickPlayerMove == 'rock' and pickComputerMove == 'paper'
      or  pickPlayerMove == 'scissors' and pickComputerMove == 'rock'
      or pickPlayerMove == 'paper' and pickComputerMove == 'scissors'):
    result = 'you lose'
  elif (pickPlayerMove == 'paper' and pickComputerMove == 'rock'
      or  pickPlayerMove == 'rock' and pickComputerMove == 'scissors'
      or pickPlayerMove == 'scissors' and pickComputerMove == 'paper'):
    result = 'you win'
  else:
    result = "I don't understand that"
  
  return result  
  
while True:
  pickPlayerMove = input('Enter rock or paper or scissors for playing or exit to leaft ').lower() 
  result = playerMove(pickPlayerMove);
  print(result)
  if pickPlayerMove == 'exit':
    break;
    