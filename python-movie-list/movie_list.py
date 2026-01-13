import json
import os

# Ensure movies.txt is always in the same folder as this script
file_path = os.path.join(os.path.dirname(__file__), "movies.txt")

def load_movies():
    """Load movies from JSON file safely."""
    try:
        with open(file_path, "r") as file:
            movies = json.load(file)
    except FileNotFoundError:
        print("No saved movies found. Starting with a fresh list.")
        movies = []
    except json.JSONDecodeError:
        print("File corrupted. Starting fresh.")
        movies = []
    return movies

def save_movies(movies):
    """Save movies to JSON file."""
    with open(file_path, "w") as file:
        json.dump(movies, file, indent=4)

def show_movies(movies):
    """Display all movies."""
    if not movies:
        print("\nNo movies were added yet.")
        return

    print("\nMovies:")
    for i, movie in enumerate(movies, start=1):
        print(f"{i}. {movie['title']} {movie['year']}")

def add_movie(movies):
    """Add a new movie with title and year."""
    title = input("Enter new movie title: ").strip()
    if not title:
        print("Movie title cannot be empty.")
        return

    year = input("Enter movie year: ").strip()
    if not year.isdigit():
        print("Year must be a number.")
        return

    movie = {"title": title, "year": int(year)}
    movies.append(movie)
    print(f"Movie '{title}' was added.")

def delete_movie(movies):
    """Delete a movie by its number."""
    if not movies:
        print("\nNo movies to delete yet.")
        return

    show_movies(movies)
    choice = input("\nEnter movie number to delete: ").strip()
    if not choice.isdigit():
        print("Please enter a valid number.")
        return

    index = int(choice) - 1
    if index < 0 or index >= len(movies):
        print("Movie number out of range.")
        return

    deleted = movies.pop(index)
    print(f"Movie '{deleted['title']}' was deleted.")

def edit_movie(movies):
    """Edit a movie's title and year."""
    if not movies:
        print("\nNo movies to edit yet.")
        return

    show_movies(movies)
    choice = input("\nEnter movie number to edit: ").strip()
    if not choice.isdigit():
        print("Please enter a valid number.")
        return

    index = int(choice) - 1
    if index < 0 or index >= len(movies):
        print("Movie number out of range.")
        return

    chosen_movie = movies[index]
    edited_title = input(f"Enter edited movie title (leave blank to keep '{chosen_movie['title']}'): ")
    if edited_title:
        chosen_movie['title'] = edited_title

    edited_year = input(f"Enter edited year (leave blank to keep '{chosen_movie['year']}'): ")
    if edited_year.isdigit():
        chosen_movie['year'] = int(edited_year)
    elif edited_year:
        print("Invalid year. Keeping old value.")

    print("Movie updated.")

def main():
    movies = load_movies()

    while True:
        print("\n1. Show Movies")
        print("2. Add a New Movie")
        print("3. Edit Movie")
        print("4. Delete Movie")
        print("5. Save and Exit")

        choice = input("Choose an option 1-5: ").strip()
        if choice not in ("1", "2", "3", "4", "5"):
            print("Please enter a valid option (1-5).")
            continue

        if choice == "1":
            show_movies(movies)
        elif choice == "2":
            add_movie(movies)
        elif choice == "3":
            edit_movie(movies)
        elif choice == "4":
            delete_movie(movies)
        elif choice == "5":
            save_movies(movies)
            print("Movie list saved. Exiting program...")
            break

main()  # call the main function
