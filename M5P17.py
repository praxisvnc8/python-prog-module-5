from pymongo import MongoClient

def check_collections(col_name):
    try:
        client = MongoClient("mongodb://localhost:27017/")
        db = client["SchoolDB"]

        existing_collections = db.list_collection_names()

        if col_name in existing_collections:
            print(f"Success: The collection '{col_name}' exists.")
            return True
        else:
            print(f"Warning: '{col_name}' not found. (Note: MongoDB dont show any empty collections")
            return False

    except Exception as e:
        print("An error occured", e)

check_collections("Students")