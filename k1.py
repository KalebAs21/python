
isStarted = False
commend = ''
while commend != 'quite':
  commend = input('Enter help if you need help ? ').lower()
  if commend == 'start':
    if not isStarted:
      print('the car is start ready to go')
      isStarted = True
    else:
      print('the car is already started')
  elif commend == 'stope':
    if isStarted:
      print('the car is stoped')
      isStarted = False
    else:
      print('the car is already stoped')  
    
  elif commend == 'help':
    print(
'''
   start to start the car
   stope to stope the car
   quite to leave the programe ''')
  elif(commend == 'quite'):
    break; 
  else:
    print("I don't understand that")
       