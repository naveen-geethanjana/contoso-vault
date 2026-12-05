# Get a message
message: str = input("Message: ")

# Count the number of letters in the given message
def count_letters(message:str) -> int:
    count: int = 0
    character: str
    for character in message:

        # Check whether the character is an uppercase letter
        if "A" <= character <= "Z":
            count += 1
        # Check whether the character is a lowercase letter    
        elif "a" <= character <= "z":
            count += 1
    return count

# Call the function and stores the returned letter count
count: int = count_letters(message)

# Display the total number of letters
print("Letters:", count)

# count = count_letters("Contoso HQ")
# print(count)

# count = count_letters("TEA-250G")
# print(count)

# count = count_letters("2026-11-01")
# print(count)

# count = count_letters("")
# print(count)