import random


class Dice:
  def roll(self):
    x = random.randint(1,6)
    y = random.randint(1,6)
    return x, y
  
  
  
dice1 = Dice()
print(dice1.roll())

max = input('How maney times you want to roll? ')
i = 1
while i <= int(max):
    i += 1 
    enter = input('if you want continue enter continue or quite to quite ').lower()
    if enter == 'continue':
      print(dice1.roll())
    if enter == 'quite':
      break;  
    