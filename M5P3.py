import pymongo
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

def find_all_records():
    try:
        client = MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=1000)

        db = client["SchoolDB"]
        collection = db["Students"]

        # The '0' means hide, '1' means show
        cursor = collection.find({})

        print("--- Retrieving all documents from 'Students' collection ---\n")

        count = 0
        for document in cursor:
            name = document.get("name", "N/A")
            roll = document.get("roll_no", "N/A")
            course = document.get("course", "N/A")
            print(f"ID: {document['_id']} | Name: {name:15} | Roll No: {roll} | Course: {course}")
            count += 1

        print(f"\nTotal documents retrieved: {count}")

    except ConnectionFailure:
        print("Error: Could not connect to MongoDB")
    except Exception as e:
        print("An error occured: ", e)

if __name__ == "__main__":
    find_all_records()