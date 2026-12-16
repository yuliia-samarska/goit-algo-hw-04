def parse_input(user_input):
    parts = user_input.strip().split()

    if not parts:
        return "", []

    command = parts[0].casefold()
    args = parts[1:]

    return command, args


def add_contact(args, contacts):
    if len(args) != 2:
        return "Invalid command."

    name, phone = args

    contacts[name] = phone

    return "Contact added."


def find_contact_key(name, contacts):
    for saved_name in contacts:
        if saved_name.casefold() == name.casefold():
            return saved_name

    return None


def change_contact(args, contacts):
    if len(args) != 2:
        return "Invalid command."

    name, phone = args

    existing_name = find_contact_key(name, contacts)

    if existing_name is None:
        return "Contact not found."

    contacts[existing_name] = phone

    return "Contact updated."
    

def show_phone(args, contacts):
    if len(args) != 1:
        return "Invalid command."

    name = args[0]

    existing_name = find_contact_key(name, contacts)

    if existing_name is None:
        return "Contact not found."

    return contacts[existing_name]


def show_all(contacts):
    if not contacts:
        return "No contacts saved."

    result = []

    for name, phone in contacts.items():
        result.append(f"{name}: {phone}")

    return "\n".join(result)


def main():
    
    print("Welcome to the assistant bot!")

    contacts = {}

    while True:
        user_input = input("Enter a command: ")

        command, args = parse_input(user_input)

        if command in ["close", "exit"] and not args:
            print("Good bye!")
            break

        elif command == "hello" and not args:
            print("How can I help you?")

        elif command == "add":
            print(add_contact(args, contacts))

        elif command == "change":
            print(change_contact(args, contacts))

        elif command == "phone":
            print(show_phone(args, contacts))

        elif command == "all" and not args:
            print(show_all(contacts))

        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()