ALPHABET_SIZE: int = 26

message: str = input("Message: ")
key: int = int(input("Key: "))

def shift_char(character: str, key: int) -> str:
    if not character.isalpha():
        return character

    elif character.isupper():
        position: int = ord(character) - ord("A")
        shifted_position: int = (position + key) % ALPHABET_SIZE
        shifted_character: str = chr(ord("A") + shifted_position)
        return shifted_character

    elif character.islower():
        position: int = ord(character) - ord("a")
        shifted_position: int = (position + key) % ALPHABET_SIZE
        shifted_character: str = chr(ord("a") + shifted_position)
        return shifted_character

def encrypt(message: str, key: int) -> str:
    ciphertext: str = ""
    for character in message:
        ciphertext += shift_char(character, key)
    return ciphertext

def decrypt(ciphertext:str, key:int) -> str:
    plaintext: str = ""
    for character in ciphertext:
        plaintext += encrypt(character, -key)
    return plaintext

ciphertext:str = encrypt(message, key)

plaintext:str = decrypt(ciphertext, key)

print("Message:", message, "Key:", key)
print("Ciphertext:", ciphertext)
print("Plaintext:", plaintext)

assert message == plaintext, "The encryption-decryption loop doesn't close."
