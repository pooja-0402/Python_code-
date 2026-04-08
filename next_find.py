def character(s,x):
    result = ""
    for i in s:
        if i==x:
          
          
            next_char = chr(ord(i)+1)
            result =  result+next_char
        else:
            result = result+i
    return result
s1=input("enter a string ")
x1=input("enetr word which you want to replace :")
print(character(s1,x1))            