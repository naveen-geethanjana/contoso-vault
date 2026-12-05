# Define the number of letters in the English alphabet
ALPHABET_SIZE: int = 26

# Get the message and encryption key
message: str = input("Message: ")
key: int = int(input("Key: ")) 

# Shift a single character by the given key value
def shift_char(charcter:str, key:int) -> str:

    # Shift uppercase letters within the alphabet
    if "A" <= charcter <="Z":
        shifted: int = ord(charcter) + key
        if shifted > ord("Z"):
            shifted -= ALPHABET_SIZE
        elif shifted < ord("A"):
            shifted += ALPHABET_SIZE
        shifted_character: str = chr(shifted)

    # Shift lowercase letters withinthe alphabet    
    elif "a" <= charcter <="z":
        shifted: int = ord(charcter) + key
        if shifted > ord("z"):
            shifted -= ALPHABET_SIZE
        elif shifted < ord("a"):
            shifted += ALPHABET_SIZE
        shifted_character: str = chr(shifted)
    else:
        shifted_character = charcter
    return shifted_character

# Enctyption process
def encrypt(message:str, key:int) -> str:
    ciphertext: str = ""
    for character in message:
        ciphertext += shift_char(character, key)
    return ciphertext

# Decryption process
def decrypt(ciphertext:str, key:int) -> str:
    plaintext: str = ""
    for character in ciphertext:
        plaintext += encrypt(character, -key)
    return plaintext

# Encrypt the message
ciphertext:str = encrypt(message, key)

# Decrypt the ciphertext
plaintext:str = decrypt(ciphertext, key)

# Verify decryption restores the original message
assert message == plaintext, "The encryption-decryption loop doesn't close."

# Display the encrypted message and decrypted ciphertext
print("Ciphertext:", ciphertext)
print("Plaintext:", plaintext)