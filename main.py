def show_intro():
    print("==============================")
    print("     MYSTERY ESCAPE GAME")
    print("==============================")
    print()
    print("You wake up in a locked room.")
    print("You need to find a way to escape.")
    print()


def show_inventory(inventory):
    print()
    print("Your Inventory:")

    if len(inventory) == 0:
        print("Your inventory is empty.")
    else:
        for item in inventory:
            print("- " + item)


def play_room():
    inventory = []

    while True:
        print()
        print("What do you want to do?")
        print("1. Check the door")
        print("2. Look under the table")
        print("3. Look at the window")
        print("4. Check inventory")
        print("5. Use the key")

        choice = input("Choose 1, 2, 3, 4, or 5: ")

        if choice == "1":
            if "Key" in inventory:
                print()
                print("You have a key.")
                print("You can use it to unlock the door.")
            else:
                print()
                print("The door is locked.")

        elif choice == "2":
            if "Key" in inventory:
                print()
                print("There is nothing else under the table.")
            else:
                print()
                print("You found a small key!")
                inventory.append("Key")

        elif choice == "3":
            print()
            print("The window is too high to reach.")

        elif choice == "4":
            show_inventory(inventory)

        elif choice == "5":
            if "Key" in inventory:
                print()
                print("You use the key.")
                print("The door opens!")
                print("You escaped the room!")
                return
            else:
                print()
                print("You don't have a key!")

        else:
            print()
            print("Invalid choice. Try again.")


def main():
    show_intro()
    play_room()


main()