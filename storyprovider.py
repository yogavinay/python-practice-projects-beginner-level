def main(): 
   while True: 

    print("\nWelcome to Story Provider:")
    print("1. Horror Story")
    print("2. Adventure Story")
    print("3. Love Story")
    print("4. Funny Story")
    print("5. Exit")

    try:
        choice = int(input("Enter your option (1-5): "))
    except ValueError:
        print("Please enter a number between 1 and 5.")
        return

    if choice == 1:
        with open('horror.txt', 'r') as file:
            contents = file.read()
        print("\n Horror Story:\n" + contents)

    elif choice == 2:
        with open('adventure.txt', 'r') as file:
            contents = file.read()
        print("\n Adventure Story:\n" + contents)

    elif choice == 3:
        with open("love.txt", "r") as file:
            contents = file.read()
        print("\nLove Story:\n" + contents)

    elif choice == 4:
        with open("funny.txt", "r") as file:
            contents = file.read()
        print("\n Funny Story:\n" + contents)

    elif choice == 5:
        print("Goodbye!")
        break
        

    else:
        print("Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()