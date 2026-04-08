def is_prime(num):
    if num <= 1:
        return False
    for i in range(2,int(num**0.5)+1):
        if num % i==0:
            return False
    return True
user_input = int(input("enter a number : "))
if is_prime(user_input):
    print("no is prime ")
else:
    print("not prime ")    
