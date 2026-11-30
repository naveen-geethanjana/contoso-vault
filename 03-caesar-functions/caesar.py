ALPHABET_SIZE: int = 26

message: str = input("Message: ")
key: int = int(input("Key: "))

def encrypt(message:str, key:int) -> str:
    ciphertext: str = ""
    for character in message:
        if "A" <= character <= "Z":
            shifted: int = ord(character) + key
            if shifted > ord("Z"):
                shifted -= ALPHABET_SIZE
                ciphertext += chr(shifted)
            else:
                ciphertext += character
    return ciphertext

ciphertext: str = encrypt(message, key)
print("Ciphertext:", ciphertext)

plaintext:str = encrypt(ciphertext, -key)
print("Plaintext", plaintext)