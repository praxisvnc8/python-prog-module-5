from pymongo import MongoClient, ASCENDING
from pymongo.errors import ConnectionFailure

def skip_records():
    try:
        client = MongoClient("mongodb://localhost:27017/")
        db = client["SchoolDB"]
        collection = db["Students"]

        page_size = 5
        page_number = 2

        records_to_skip = (page_number - 1) * page_size # skipping firs 5 records

        cursor = collection.find().sort('roll_no', ASCENDING).skip(records_to_skip).limit(page_size)

        for student in cursor:
            print(f"Roll No: {student['roll_no']} | Name: {student['name']}")

    except ConnectionFailure:
        print("Could not connect to MongoDB, is the server running?")
    except Exception as e:
        print("An error occurred", e)

if __name__ == '__main__':
    skip_records()