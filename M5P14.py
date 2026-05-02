from pymongo import MongoClient, ASCENDING

def drop_indexing():
    try:
        client = MongoClient("mongodb://localhost:27017/")
        db = client["SchoolDB"]
        collection = db["Students"]

        collection.drop_index("name_1") # dropping a specific index by its name
        collection.drop_index([("course",1), ("year", 1)]) # dropping a compound index
        collection.drop_indexes() # drops all indexes

        print("Cleanup complete, all indexes are cleared")

    except Exception as e:
        print("An error occured", e)

if __name__ == '__main__':
    drop_indexing()
