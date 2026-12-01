ALPHABET_SIZE: int = 26

message: str = input("Message: ")
key: int = int(input("Key: ")) 

def shift_char(charcter:str, key:int) -> str:
    if "A" <= charcter <="Z":
        shifted: int = ord(charcter) + key
        if shifted > ord("Z"):
            shifted -= ALPHABET_SIZE
        shifted_character: str = chr(shifted)
    else:
        shifted_character = charcter
    return shifted_character

def encrypt(message:str, key:int) -> str:
    ciphertext: str = ""
    for character in message:
        ciphertext += shift_char(character, key)
    return ciphertext


print(shift_char("A", 3)) 