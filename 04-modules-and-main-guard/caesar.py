# Define the number of letters in the English alphabet
ALPHABET_SIZE: int = 26

# Get the message and encryption key
message: str = input("Message: ")
key: int = int(input("Key: "))

# Shift a single character by the given key value
def shift_char(character: str, key: int) -> str:
    if not character.isalpha():
        return character

    # Shift uppercase letters within the alphabet
    elif character.isupper():
        position: int = ord(character) - ord("A")
        shifted_position: int = (position + key) % ALPHABET_SIZE
        shifted_character: str = chr(ord("A") + shifted_position)
        return shifted_character

    # Shift lowercase letters withinthe alphabet    
    elif character.islower():
        position: int = ord(character) - ord("a")
        shifted_position: int = (position + key) % ALPHABET_SIZE
        shifted_character: str = chr(ord("a") + shifted_position)
        return shifted_character

# Enctyption process
def encrypt(message: str, key: int) -> str:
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

# Display themessage, key, encrypted message and decrypted ciphertext
print("Message:", message, "Key:", key)
print("Ciphertext:", ciphertext)
print("Plaintext:", plaintext)

# Verify decryption restores the original message
assert message == plaintext, "The encryption-decryption loop doesn't close."
