def fine_cv(text):
    vowels= "aeiouAEIOU"
    v=0
    c=0
    s=0
    for char in text:
           if char in vowels:
                 v +=1
           elif char == " ":
                   s +=1
           elif char.isalpha():
                 c +=1
    return v,s,c
           
input_text =(input("enter a text : "))    
v,s,c= fine_cv(input_text)    
             
print(f"vowels are : {v}")
print(f"consonanats are :{c} ")
print(f"spaces are :{s}")