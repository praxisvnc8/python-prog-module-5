from pymongo import MongoClient

def multiple_delete():
    try:
        client = MongoClient("mongodb://localhost:27017/")
        db = client["SchoolDB"]
        collection = db["Students"]

        target_filter = {"year": 2026}

        result = collection.delete_many(target_filter)

        print(f"Acknowledgement: {result.acknowledged}")
        print(f"Total documents deleted: {result.deleted_count}")

    except Exception as e:
        print("An error Occurred: ", e)

if __name__ == '__main__':
    multiple_delete()