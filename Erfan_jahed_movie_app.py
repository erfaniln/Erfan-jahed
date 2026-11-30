films = []

def add_film():
    name = input("Enter film name: ")
    year = int(input("Enter film year: "))
    score = float(input("Enter film score: "))

    film = (name, year, score)
    films.append(film)

    print("Film added!")


def remove_film():
    name = input("Enter film name: ")

    for film in films:
        if film[0] == name:
            films.remove(film)
            print("Film removed!")
            return

    print("Film not found!")


def show_films():
    if len(films) == 0:
        print("List is empty!")
    else:
        for film in films:
            print("Name:", film[0])
            print("Year:", film[1])
            print("Score:", film[2])
            print("----------------")


def sort_films():
    films.sort()

    print("Films sorted!")
    show_films()


while True:
    print("\n--- Watchlist Manager ---")
    print("1. Add film")
    print("2. Remove film")
    print("3. Show films")
    print("4. Sort films")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_film()

    elif choice == "2":
        remove_film()

    elif choice == "3":
        show_films()

    elif choice == "4":
        sort_films()

    elif choice == "5":
        print("Program finished!")
        break

    else:
        print("Wrong choice!")
