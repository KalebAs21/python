

def sortingNumber(arr):
  n = len(arr)
  for i in range (n):
    for j in range(n - i -1):
      if arr[j] > arr[j + 1]:
        arr[j + 1], arr[j] = arr[j], arr[j + 1]
  return arr
      
  



number = [3, 1, 5, 9, 8,4] 
sortedNum = sortingNumber(number)   
print(sortedNum)
for i in range(4):
  print(i)