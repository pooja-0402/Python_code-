def odd(n):
    if n%2 ==0 :
        return False
    else:
        return True
    

num = int(input("enter a number"))
if odd(num) :
        print("number is odd" )
else:
        print("number is even")    