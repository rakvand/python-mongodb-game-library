from pymongo import MongoClient
from bson import ObjectId

client = MongoClient("mongodb://localhost:27017/")
db = client["game_library"]

print("Welcome to the game library application!")

def print_commands():
    print("Commands:")
    print("\t1) List games")
    print("\t2) Add a game")
    print("\t3) Edit a game")
    print("\t4) Delete a game")
    print("\t5) List developers")
    print("\t6) Add a developer")
    print("\t7) Edit a developer")
    print("\t8) Delete a developer")
    print("\t9) Exit application")

def add_game():
    print("Provide the game's information")
    title = input("Title:")
    year = int(input("Year:"))
    genres = [genre.strip() for genre in input("Genres (comma separated):").split(",")]
    platforms = [platform.strip() for platform in input("Platforms (comma separated):").split(",")]
    disc = input("Has a disc? (yes/no):").lower() == "yes"
    developer = ObjectId(input("Developer ID:"))
    
    # Insert the game into the database
    db.games.insert_one({
        "title": title,
        "year": year,
        "genres": genres,
        "platforms": platforms,
        "disc": disc,
        "developer_id": developer
    })
    
    print(f"Game {title} has been added!")

def list_games():
    # Find all the games from the database and print their information
    games = db.games.aggregate([
        {
            "$lookup": {
                "from": "developers",
                "localField": "developer_id",
                "foreignField": "_id",
                "as": "developer"
            }
        }
    ])

    for game in games:
        print(f"Game ID: {game['_id']}")
        print(f"Title: {game['title']}")
        print(f"Year: {game['year']}")
        print(f"Genres: {', '.join(game['genres'])}")
        print(f"Platforms: {', '.join(game['platforms'])}")
        print(f"Has disc: {'Yes' if game['disc'] else 'No'}")
        print(f"Developer ID: {game['developer_id']}")

        if game["developer"]:
            developer = game["developer"][0]
            print(f"Developer: {developer['name']}")
            print(f"Founding year: {developer['founding_year']}")
            print(f"Country: {developer['country']}")
        else:
            print("Developer info not found")

        print("------------------------")

def edit_game():
    print("Which game do you want to edit?")
    game_id = ObjectId(input("Game ID:"))
    print("Provide the new information for the game")
    # Request new values for the game's fields from the user and update them based on the game's id
    title = input("Title:")
    year = int(input("Year:"))
    genres = [genre.strip() for genre in input("Genres (comma separated):").split(",")]
    platforms = [platform.strip() for platform in input("Platforms (comma separated):").split(",")]
    disc = input("Has a disc? (yes/no):").lower() == "yes"
    developer = ObjectId(input("Developer ID:"))

    result = db.games.update_one(
        {"_id": game_id},
        {"$set": {
            "title": title,
            "year": year,
            "genres": genres,
            "platforms": platforms,
            "disc": disc,
            "developer_id": developer
        }}
    )
    if result.matched_count > 0:
        print(f"Game {title} has been updated!")
    else:
        print("Game not found.")

def delete_game():
    # Request game's id from the user and delete it
    print("Which game do you want to delete?")
    game_id = ObjectId(input("Game ID:"))
    result = db.games.delete_one({"_id": game_id})
    if result.deleted_count > 0:
        print("Game deleted!")
    else:
        print("Game not found.")

def add_developer():
    print("Provide the developer's information")
    name = input("Name:")
    founding_year = int(input("Founding year:"))
    country = input("Country:")
    
    # Insert the developer into the database
    db.developers.insert_one({
        "name": name,
        "founding_year": founding_year,
        "country": country
    })
    
    print(f"Developer {name} has been added!")

def list_developers():
    # Find all the developers from the database and print their information
    developers = db.developers.find()

    for developer in developers:
        print(f"Developer ID: {developer['_id']}")
        print(f"Name: {developer['name']}")
        print(f"Founding year: {developer['founding_year']}")
        print(f"Country: {developer['country']}")
        print("------------------------")

def edit_developer():
    print("Which developer do you want to edit?")
    developer_id = ObjectId(input("Developer ID:"))
    print("Provide the new information for the developer")
    # Request new values for the developer's fields from the user and update them based on the developer's id
    name = input("Name:")
    founding_year = int(input("Founding year:"))
    country = input("Country:")

    result = db.developers.update_one(
        {"_id": developer_id},
        {"$set": {
            "name": name,
            "founding_year": founding_year,
            "country": country
        }}
    )
    if result.matched_count > 0:
        print(f"Developer {name} has been updated!")
    else:
        print("Developer not found.")

def delete_developer():
    # Request developer's id from the user and delete it
    print("Which developer do you want to delete?")
    developer_id = ObjectId(input("Developer ID:"))
    result = db.developers.delete_one({"_id": developer_id})
    if result.deleted_count > 0:
        print("Developer deleted!")
    else:
        print("Developer not found.")

print_commands()

while True:
    command = input("Type in the command number:")
    
    if command == "1":
        list_games()
    elif command == "2":
        add_game()
    elif command == "3":
        edit_game()
    elif command == "4":
        delete_game()
    elif command == "5":
        list_developers()
    elif command == "6":
        add_developer()
    elif command == "7":
        edit_developer()
    elif command == "8":
        delete_developer()
    elif command == "9":
        break
    else:
        print("I don't know that command")

print("Goodbye!")
