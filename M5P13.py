from pymongo import MongoClient, ASCENDING

def indexing():
    try:
        client = MongoClient("mongodb://localhost:27017/")
        db = client["SchoolDB"]
        collection = db["Students"]

        # creating a single index
        index_name = collection.create_index([("name", ASCENDING)])
        print(f"Single index created by name: {index_name}")

        # creating compound index

        compound_index = collection.create_index([("course", ASCENDING), ("year", ASCENDING)])
        print(f"Created compound index by course and year: {compound_index}")

        # creating unique index for roll_no

        unique_index = collection.create_index([("roll_no", ASCENDING)], unique = True )
        print(f"Created unique index for roll no: {unique_index}")

    except Exception as e:
        print("An error occurred: ", e)

if __name__ == '__main__':
    indexing()