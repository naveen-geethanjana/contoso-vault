from caesar import decrypt, encrypt

KEY_LIMIT_MIN: int = 1
KEY_LIMIT_MAX: int = 25
NUMBER_OF_TRIES: int = 3



def create_document(
    documents: list[dict],
    title: str,
    body: str,
    key: int,
) -> dict:
    document: dict = {
        "id": len(documents) + 1,
        "title": title,
        "body": encrypt(body, key),
        "check": encrypt("CONTOSO-VAULT", key),
    }
    documents.append(document)

    return document


def check_key(
        document: dict,
        key: int
) -> bool:
    return decrypt(document["check"], key) == "CONTOSO-VAULT"


def find_document(
        documents: list[dict],
        number: int
)-> dict | None:
    for document in documents:
        if document["id"] == number:
            return document
    return None
    


if __name__ == "__main__":
    documents: list[dict] = []

    while True:
        print("1. Create")
        print("2. List")
        print("3. Read")
        print("4. Quit")
        choice: str = input("Choice: ")

        if choice == "1":
            title: str = input("Title: ")
            body: str = input("Body: ")
            key: int = int(input("Key: "))
            while key < KEY_LIMIT_MIN or key > KEY_LIMIT_MAX:
                print("Key must be from 1 to 25.")
                key: int = int(input("Key: "))
            document: dict = create_document(documents, title, body, key)
            number: int = document["id"]
            print(f"Saved document {number}.")
        elif choice == "2":
            if len(documents) == 0:
                print("No documents.")
            else:
                for document in documents:
                    number = document["id"]
                    title = document["title"]
                    print(f"{number}. {title}")
        elif choice == "3":
            number: int = int(input("ID: "))
            found_document: dict | None = find_document(documents, number)
            if found_document is None:
                print("No such document.")
            else:
                for attempt in range(NUMBER_OF_TRIES):
                    key: int = int(input("Key: "))
                    if check_key(found_document, key) == True:
                        decrypted_document: str = decrypt(found_document["body"], key)
                        print(f"Body: {decrypted_document}")
                        break
                    else:
                        print("Wrong key.")
                else:
                    print("Too many attempts.")
        elif choice == "4":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")
