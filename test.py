def arm(n):

 s = str(n)
 num = len(s)
 total = sum(int(digit)**num for digit in s)

 return total == n
    
number = int(input("enter a number"))
if arm(number):
 print("yes it is armstrong number ")
else:
     print("not armstrog")