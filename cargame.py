

commend = ''
started = False
while commend.lower() != 'quite':
  commend = input('> ').lower()
  if commend == 'start':
      if started:
          print('the car is already started')
      else:
          started = True
          print('car is started; ready to go')
  elif commend == 'stop':
    if not started:
        print('the car is already stopped')
    else :
        started =  False
        print("the car is stoped")
  elif commend == 'help':
    print(
      """"
    start: to start the car
    stop: to stop the car
    quite: to quite 
    
    """
    )
  
  elif commend == 'quite':  
    break
  else:
      print("sorry I don't understand")