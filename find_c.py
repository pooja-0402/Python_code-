def update_code(text):
    result = ""
    vowels = "aeiouAEIOU"

    for char in text:
        if char in vowels:
            # जर अक्षर स्वर असेल, तर त्याच्या पुढचे अक्षर घ्या
            ascii_number = ord(char)      # अक्षराचा नंबर मिळवा (उदा. a = 97)
            next_ascii = ascii_number + 1 # नंबरमध्ये १ मिळवा (97 + 1 = 98)
            new_char = chr(next_ascii)    # नंबरचे पुन्हा अक्षरात रूपांतर करा (98 = b)
            result = result + new_char    # नवीन अक्षर जोडा
        else:
            # जर स्वर नसेल, तर अक्षर जसेच्या तसे ठेवा
            result = result + char
            
    return result

# युजरकडून नाव किंवा कोड घेणे
msg = input("तुमचा कोड लिहा: ")
print("बदलेला कोड:", update_code(msg))