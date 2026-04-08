def find(text):
    vowels = "aeiouAEIOU"
    v = 0
    c = 0
    s = 0

    for char in text:
                                    # १. स्वर तपासणे (Vowels)
        if char in vowels:
            v += 1
        
                                            # २. स्पेस तपासणे (Spaces)
        elif char == " ":
            s += 1
            
                                               # ३. व्यंजने तपासणे (Consonants)
                                                 # char.isalpha() हे सुनिश्चित करते की ते केवळ अक्षर आहे (नंबर किंवा चिन्ह नाही)
        elif char.isalpha():
            c += 1
            
    return v, c, s

                                                      # युजरकडून इनपुट घेणे
input_str = "TCS NQT 2026 Preparation"

v, c, s = find(input_str)

print(f"Vowels (स्वर): {v}")
print(f"Consonants (व्यंजने): {c}")
print(f"Spaces (जागा): {s}")