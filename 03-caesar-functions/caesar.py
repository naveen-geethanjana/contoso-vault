ALPHABET_SIZE: int = 26

message: str = input("Message: ")
key: int = int(input("Key: ")) 

def shift_char(charcter:str, key:int) -> str:
    if "A" <= charcter <="Z":
        shifted: int = ord(charcter) + key
        if shifted > ord("Z"):
            shifted -= ALPHABET_SIZE
        elif shifted < ord("A"):
            shifted += ALPHABET_SIZE
        shifted_character: str = chr(shifted)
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

def encrypt(message:str, key:int) -> str:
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

assert message == plaintext, "The encryption-decryption loop doesn't close."

print("Ciphertext:", ciphertext)
print("Plaintext:", plaintext)