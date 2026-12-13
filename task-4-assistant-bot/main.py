def main():
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")

        if user_input.strip().lower() in ["close", "exit"]:
            print("Good bye!")
            break
        
if __name__ == "__main__":
    main()