#decrypt advanced prog.

import string

def decrypt(message, shift):
    alphabet = string.ascii_lowercase
    decrypted_message= ""
    
    for letter in message:
        if letter.lower() in alphabet:
            original_position = alphabet.index(letter.lower())
            new_position = (original_position - shift) % 26
            decrypted_letter = alphabet[new_position]
             
            if letter.isupper():
                decrypted_letter = decrypted_letter.upper()
                
            decrypted_message += decrypted_letter
        
        else:
            decrypted_message += letter
            
    print("decrypted message: " ,decrypted_message)
        
user_message = input("enter a message: ")
shift_number = int(input("enter a shift number: "))

decrypt(user_message, shift_number)


