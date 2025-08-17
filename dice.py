import random
from pathlib import Path

path = Path("email")

print(path.rmdir())

class Dice:
    
  
  def roll(self):
    first = random.randint(1, 6)
    second = random.randint(1, 6)
    return first, second

dice = Dice()
print(dice.roll())
    
  