import random
import string

while True:
    print("\n======= === MAIN MENU ==========")
    print("1. Password Generator")
    print("2. Number Guessing Game")
    print("3. Exit")

    choice = input("Choose an option: ")

    
    if choice == "1":
        print("\n--- Password Generator ---")

        length = int(input("Enter password length: "))

        if length <= 0:
            print("Invalid password length!")

        else:
            characters = string.ascii_letters + string.digits + string.punctuation

            password = ""

            for i in range(length):
                password += random.choice(characters)

            print("Your password is:", password)

  
    elif choice == "2":
        print("\n--- Number Guessing Game ---")

        c_num = random.randint(1, 100)
        chance = 7

        for i in range(7):
            e_num = int(input("Guess the number (1-100): "))

            if e_num == c_num:
                print("tabrik You won! ❤️")
                break

            elif e_num > c_num:
                chance -= 1
                print(f"bigger! {chance} chances left.")

            else:
                chance -= 1
                print(f"smaller! {chance} chances left.")

        else:
            print("Game Over! You lose!")
            print("The correct number was:", c_num)


    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice! Try again.")