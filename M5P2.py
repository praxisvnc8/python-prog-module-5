
import pymongo
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure


def get_next_roll_number():
    try:
        client = MongoClient("mongodb://localhost:27017/")
        db = client["SchoolDB"]

        # We use $setOnInsert to set the starting point only if the document is created now.
        ret = db.counters.find_one_and_update(
            {"_id": "student_roll_no"},
            {
                "$inc": {"seq": 1},
                "$setOnInsert": {"seq": 101}
            },
            upsert=True,
            return_document=True
        )
        return ret["seq"]
    except Exception as e:
        print("An error occurred:", e)
        return None

def insert_multiple_records():
    try:
        client = MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=1000)

        db = client["SchoolDB"]
        collection = db["Students"]

        # Bulk update logic: Increment all roll numbers less than 11 by 110
        # This moves 1 -> 111, 2 -> 112, etc.
        # collection.update_many(
        #     {"roll_no": {"$lt": 11}},
        #     {"$inc": {"roll_no": 110}}
        # )
        #
        # print("Existing low roll numbers have been migrated.")

        student_list = [
            {"name": "Diana Prince", "roll_no": get_next_roll_number(), "course": "History", "year": 2024},
            {"name": "Barry Allen", "roll_no": get_next_roll_number(), "course": "Physics", "year": 2025},
            {"name": "Arthur Curry", "roll_no": get_next_roll_number(), "course": "Marine Biology", "year": 2026},
            {"name": "Victor Stone", "roll_no": get_next_roll_number(), "course": "Cybernetics", "year": 2025},
            {"name": "Hal Jordan", "roll_no": get_next_roll_number(), "course": "Aerospace Engineering", "year": 2024},
            {"name": "Selina Kyle", "roll_no": get_next_roll_number(), "course": "Criminal Justice", "year": 2026},
            {"name": "Oliver Queen", "roll_no": get_next_roll_number(), "course": "Economics", "year": 2025},
            {"name": "Wanda Maximoff", "roll_no": get_next_roll_number(), "course": "Psychology", "year": 2024},
            {"name": "Stephen Strange", "roll_no": get_next_roll_number(), "course": "Medicine", "year": 2026},
            {"name": "Natasha Romanoff", "roll_no": get_next_roll_number(), "course": "International Relations",
             "year": 2025}
        ]

        result = collection.insert_many(student_list)
        print("Successfully inserted {} records".format(len(result.inserted_ids)))
        print("List of generated IDs by MongoDb:")
        for doc_id in result.inserted_ids:
            print(f"- {doc_id}")

        # Create a unique index on roll_no
        collection.create_index([("roll_no", pymongo.ASCENDING)], unique=True)

    except ConnectionFailure:
        print("Error: Could not connect to MongoDB. Is the service running?")
    except Exception as e:
        print("An error occurred:", e)

if __name__ == "__main__":
    insert_multiple_records()