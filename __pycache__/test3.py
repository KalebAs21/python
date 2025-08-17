class Person:
  def __init__(self, name):
    self.name = name
  def talk(self):
    print(f'{self.name} you can talk') 
    
    
person = Person("John")
person.talk()     
    
phone = input('phone ')
ma = {
  "1": 'one',
  "2": 'two',
  "3": 'three',
  "4": 'foure'
}
worda = ''
for num in phone:
  worda += ma.get(num, '!');
worda.split()  
print(worda);
  
li = [3, 2, 6, 10, 7, 9]
max = li[0]
for item in li:
  
  if item > max:
    max = item; 
print(max);  
list = [5, 2, 2, 5, 2, 2]
for x_cout in list:
  output = ''
  for cout in range(x_cout):
    output += 'x'
    
  print(output);  
  
prices = [20, 30, 40]
for item in prices:
  item += item
print(item);  
cors = "python for bignners"
print(cors[3:5])
is_car_started = True
is_car_stoped = True
while True:
  commend = input('> ')
  commend.lower()
  if commend == "start":
    if is_car_stoped:
      print('the car is started ready to go..')
      is_car_stoped = False
      
    else :
      
      print('the car is already started')  
  elif commend == "stop":
    if is_car_started:
      print('the car is stoped')
      is_car_started = False;
    else:
      print('the car is already stoped')
      
  elif commend == 'quite':
    break;
  if commend == 'help':
    print(
       """
       start for to start the car
       stop for to stope the car 
       quite to the programe
      
  """
    )
    
else:
    print("I don't understand that")
     

  
      
i = 1
while i < 5:
  print('$'*i)
  i += 1 
weight = int(input(' Ente your wieght? '))
unit = input(' lb or kg ')
unit.lower()
if unit == 'lb':
  print(f'your wieght is {weight*0.45}')
elif unit == 'kg':
  print(f'your weight is {weight*2.2}')
name = input('Enter your name? ')
if len(name) < 3:
  print('name is at least three caracter')
  
elif len(name) > 50:
  print('name is too long')
else:
  print('name is good')
house_price = 1000000
is_good_cridit = True
if is_good_cridit:
  house_price -= 1000000*0.2
else:
  house_price -= 1000000*0.1
print(house_price)   
   
course = 'Python for Bignners'
print(course.find('f'))
name = input('what is your name? ')
fevorite_color = input('what is your favorite color? ')
print(name + ' likes ' + fevorite_color)

wight_inkilograme = input('your wight in killograme? ')
wight_inpound = 1.29*int(wight_inkilograme)
print(wight_inpound)

