def char(s):
    s=s.lower()
    freq = {}
    for char in s:
        if char in freq:
            freq[char] +=1
        else:
            freq[char] = 1  
    print(freq) 
user_input=input("enter a string : ")
char(user_input)
