

def digital_sum(numbers):
  if numbers == 0:
    return 0
  total = 0
  while numbers > 0:
    digit = numbers % 10
    total += digit
    numbers = int(numbers/10);
  return total;


total = digital_sum(1234); 
    
print(total)