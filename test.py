import random
import test2
import file
from test2 import lb_to_kg
from file import find_max

print(lb_to_kg(100))

numbers = [1 ,4, 2, 5]
max = find_max(numbers)
print(max);
part = [44, 49, 84, 55]
for nu in part:
  print(nu);
  
b = [2, 4, 6, 9]
for number in b:
  print(number);
  for i in range(3):
    print(random.randint(10, 30));
member = ["kaleb", "Abaw", "kaleb", "Abaw"]
leader = random.choice(member)
print(leader);

weight = input('Enter your weight? ')

print('lbs(l) or kg(k)')

x = input()
if x=='k':
 print(int(weight)*0.45)
if x=='l':
  print(int(weight)/0.45)
secrite_number = 9
guss_count = 0
guss_limt = 3
while guss_count < guss_limt:
  guss = int(input('Enter number: '))
  guss_count += 1
  if guss == secrite_number:
    print('You win')




  
    
  
