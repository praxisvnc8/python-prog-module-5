from pymongo import MongoClient, DESCENDING, ASCENDING


def find_sorted():
    try:
        client = MongoClient("mongodb://localhost:27017/")
        db = client["SchoolDB"]
        collection = db["Students"]

        sort_criteria = [
            ("year", DESCENDING),
            ("name", ASCENDING)
        ]

        cursor = collection.find().sort(sort_criteria)

        for record in cursor:
            print(record)

    except Exception as e:
        print("An error occured", e)

if __name__ == '__main__':
    find_sorted()