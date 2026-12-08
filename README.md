# Game Library Application

A simple game library application built with Python and MongoDB.

## Features

- List games and their information
- Add new games
- Edit existing games
- Delete games
- List developers and their information
- Add, edit and delete developers
- Display developer information associated with each game using MongoDB `$lookup`

## Technologies & Requirements

- Python
- MongoDB
- PyMongo

Install PyMongo using:

`python -m pip install pymongo`

## Running the application

1. Make sure MongoDB is running locally on `mongodb://localhost:27017/`.
2. Make sure the database `game_library` is available.
3. Run the application:

`python main.py`
