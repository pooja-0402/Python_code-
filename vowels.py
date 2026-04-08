def vowels(t):
    vowels = "aeiouAEIOU"
    v = 0
    c = 0
    s = 0
    for char in t:
        if char in vowels:
            v += 1
        elif char.isalpha():
           c +=1
        elif char.isspace():
              s +=1
    print(f"vowels :{v} , consonant {c}, space {s}")
user_input = input("enter a strng :")
vowels(user_input)
    