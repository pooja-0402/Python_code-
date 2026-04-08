def palindrom(s):
  s=s.lower()

  if s==s[::-1]:
  
    return True
  else:
     return False



user_input=input("enter a string to check palindrom : ")
if palindrom(user_input):
 print("string is palindrom")
 
else:
   print("not palindrom")
