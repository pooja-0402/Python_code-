def char_freq(s):
    freq= {}
    for char in s:
        if char in freq:
            freq[char] +=1
        else:
            freq[char] = 1
    result = [f"{k}:{v}" for k , v in freq.items()] 
    print(" , ".join(result))     
user_input= input("enter a characters : ")    
char_freq(user_input)    
