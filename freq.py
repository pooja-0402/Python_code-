arr= [4,5,4,3,5,2,3]
frequency = {}
for item in arr:
   if item in frequency:
      frequency[item]  +=1
   else:
      frequency[item] = 1
print("frequency of elements",frequency)      

