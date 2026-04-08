def character(s,x):
    result = ""
    for i in s:
        if x==0:
            next_char = chr(ord(char)+1)
            result =  result+next_char
        else:
            result = result+i
    return result
s1=input("enter a string ")
x1=input("enetr word which you want to replace :")
print(character(s1,x1))            