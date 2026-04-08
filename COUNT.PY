def count_vc(s):
    vowels= "aeiouAEIOU"
    v=0
    c=0
    for char in s: 
     if char.isalpha():

      if char in vowels:
        v +=1
      else:
        c +=1
    print(f"vovwels {v}, consonants {c}")   

user_input=input("enter a string : ")  
count_vc(user_input)
 
