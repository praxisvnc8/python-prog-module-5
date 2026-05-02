import pymongo
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

def insert_lab_data():
    try:
        client = MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=1000)
        client.admin.command('ping')
        print("Connected to MongoDB successfully!")

        db = client["LabDatabase"]
        collection = db["Practical_1"]

        student_record = {
            "student_name": "Levi Ackerman",
            "assignment" : "Practical No. 1",
            "status" : "Completed",
            "platform" : "fedora 43"
        }

        result = collection.insert_one(student_record)

        print(f"Success ! Document ID: {result.inserted_id}")

    except ConnectionFailure:
        print("Error: Could not connect to MongoDB. Is the service running?")
    except Exception as e:
        print(f"An error occured: {e}")

if __name__ == "__main__":
    insert_lab_data()