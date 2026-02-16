#DanielvanGorp 
#CIS261
#MovieGuidePart2

def create_initial_file():
    initial_movies = ["Cat on a Hot Tin Roof",
                      "On the Waterfront",
                      "Monty Python and the Holy Grail"]

    try:
        with open("movies.txt", "r") as file:
            if file.read().strip():
                return
    except FileNotFoundError:
        pass

    with open("movies.txt", "w") as file:
        print(*initial_movies, sep="\n", file=file)

def load_movies():
    movies = []
    try:
        with open("movies.txt", "r") as file:
            for line in file:
                cleaned = line.strip()
                if cleaned:
                    movies.append(cleaned)
    except FileNotFoundError:
        pass
    return movies

def save_movies(movies):
    with open("movies.txt", "w") as file:
        print(*movies, sep="\n", file=file)

def display_menu():
    print("The Movie List Program")
    print()
    print("COMMAND MENU")
    print("list - List all movies")
    print("add - Add a movie")
    print("del - Delete a movie")
    print("exit - Exit program")

def list_movies(movies):
    print()
    print("Current Movie List:")
    for i, movie in enumerate(movies, 1):
        print(str(i) + ". " + str(movie))

def add_movie(movies):
    print()
    title = input("Enter movie title to add: ").strip()
    if title:
        movies.append(title)
        print(str(title) + " was added.")
        save_movies(movies)
    else:
        print("No title entered, nothing was added to the list.")

def delete_movie(movies):
    try:
        print()
        num = int(input("Enter number of movie to delete: "))
        if 1 <= num <= len(movies):
            removed = movies.pop(num - 1)
            print(str(removed) + " was removed.")
            save_movies(movies)
        else:
            print()
            print("Invalid movie number entered, please select a valid number.")
    except ValueError:
        print("Invalid input, please enter a number.")

create_initial_file()

movies = load_movies()

display_menu()

while True:
    choice = input("Enter command from the menu above: ").strip()

    if choice == 'list':
        list_movies(movies)

    elif choice == 'add':
        add_movie(movies)

    elif choice == 'del':
        delete_movie(movies)

    elif choice == 'exit':
        print("Have a good day!")
        break

    else:
        print("Invalid command choice, please enter a command from the menu above.")
        