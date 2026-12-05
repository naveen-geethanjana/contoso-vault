message: str = input("Message: ")

def count_letters(message:str) -> int:
    count: int = 0
    character: str
    for character in message:
        if "A" <= character <= "Z":
            count += 1
        elif "a" <= character <= "z":
            count += 1
    return count

count: int = count_letters(message)
print("Letters:", count)

# count = count_letters("Contoso HQ")
# print(count)

# count = count_letters("TEA-250G")
# print(count)

# count = count_letters("2026-11-01")
# print(count)

# count = count_letters("")
# print(count)