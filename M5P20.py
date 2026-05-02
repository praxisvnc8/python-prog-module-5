import os
import urllib
from pathlib import Path

from pymongo import MongoClient
import pymongo
from dotenv import load_dotenv

env_path = Path(__file__).parent / '.env' # using path due to .env not getting read
load_dotenv(dotenv_path=env_path)

user = os.getenv("MONGO_USER")
password = os.getenv("MONGO_PASS")
cluster = os.getenv("MONGO_CLUSTER")

# This converts characters like '@' into '%40' so the URL doesn't break
safe_password = urllib.parse.quote_plus(password)

CONNECTION_STRING = f"mongodb+srv://{user}:{safe_password}@{cluster}/?retryWrites=true&w=majority"

def connect_to_atlas():
    try:
        client = MongoClient(CONNECTION_STRING)
        db = client["SchoolDB"]
        collection = db["Students"]

        client.admin.command('ping')
        print("Securely connected to MongoDB Atlas !!!")

        # Inserting records into MongoDB Atlas

        students_list = [
                {
                    "course": "History",
                    "name": "Diana Prince",
                    "roll_no": 104,
                    "year": 2024
                },
                {
                    "course": "Biology",
                    "name": "Emma Watson",
                    "roll_no": 102,
                    "year": 2025
                },
                {
                    "course": "Criminal Justice",
                    "name": "Bruce Wayne",
                    "roll_no": 103,
                    "year": 2026
                },
                {
                    "course": "History",
                    "name": "Diana Prince",
                    "roll_no": 111,
                    "year": 2024
                },
                {
                    "course": "Physics",
                    "name": "Barry Allen",
                    "roll_no": 112,
                    "year": 2025
                },
                {
                    "course": "Marine Biology",
                    "name": "Arthur Curry",
                    "roll_no": 113,
                    "year": 2026
                },
                {
                    "course": "Cybernetics",
                    "name": "Victor Stone",
                    "roll_no": 114,
                    "year": 2025
                },
                {
                    "course": "Aerospace Engineering",
                    "name": "Hal Jordan",
                    "roll_no": 115,
                    "year": 2024
                },
                {
                    "course": "Criminal Justice",
                    "name": "Selina Kyle",
                    "roll_no": 116,
                    "year": 2026
                },
                {
                    "course": "Economics",
                    "name": "Oliver Queen",
                    "roll_no": 117,
                    "year": 2025
                },
                {
                    "course": "Psychology",
                    "name": "Wanda Maximoff",
                    "roll_no": 118,
                    "year": 2024
                },
                {
                    "course": "Medicine",
                    "name": "Stephen Strange",
                    "roll_no": 119,
                    "year": 2026
                },
                {
                    "course": "International Relations",
                    "name": "Natasha Romanoff",
                    "roll_no": 120,
                    "year": 2025
                },
                {
                    "course": "History",
                    "name": "Diana Prince",
                    "roll_no": 121,
                    "year": 2024
                }
        ]

        result_many = collection.insert_many(students_list)
        print(f"Successfully Inserted {len(result_many.inserted_ids)} Records.")

    except Exception as e:
        print("An error occurred", e)

if __name__ == '__main__':
    connect_to_atlas()