from pymongo import MongoClient, DESCENDING

def limit_query():
    try:
        client = MongoClient("mongodb://localhost:27017/")
        db = client["SchoolDB"]
        collection = db["Students"]

        cursor = collection.find().sort("roll_no", DESCENDING).limit(3) # top three recent admitted students

        for student in cursor:
            print(f"Roll No: {student['roll_no']} | Name: {student['name']}")

    except Exception as e:
        print("An error occured")

if __name__ == '__main__':
    limit_query()