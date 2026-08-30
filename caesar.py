def caesar(text, shift, encrypt=True):

    if not isinstance(shift, int):
        return 'Shift must be an integer value.'

    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'

    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    if not encrypt:
        shift = - shift
    
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    encrypted_text = text.translate(translation_table)
    return encrypted_text

def encrypt(text, shift):
    return caesar(text, shift)
    
def decrypt(text, shift):
    return caesar(text, shift, encrypt=False)
message = input("Enter your message: ")
choice = input("Type E for encrpt or type D for decrypt: ").strip().upper()
shift = int(input("Enter a shift value (1 - 25): "))


if choice == 'E':
    
    result = encrypt(message, shift)
    print("Encrypted message:", result)

elif choice == 'D':    
    result = decrypt(message, shift)
    print("Decrypted message:", result)
else:
    print("Invalid choice. Please select 'E' to encrypt or 'D' to decrypt.")