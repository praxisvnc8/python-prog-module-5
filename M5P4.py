import pymongo
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

def find_by_field():
    try:
        client = MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=1000)

        db = client["SchoolDB"]
        collection = db["Students"]

        # The '0' means hide, '1' means show
        search_query = {"name" : "Bruce Wayne"}
        result = collection.find(search_query)

        print("--- Retrieving document by specified field ---\n")

        found_any = False

        for document in result:
            print(document)
            found_any = True
            print(f"Matches found: {document}")

        if not found_any:
            print("No documents found")

    except ConnectionFailure:
        print("Error: Could not connect to MongoDB")
    except Exception as e:
        print("An error occured: ", e)

if __name__ == "__main__":
    find_by_field()