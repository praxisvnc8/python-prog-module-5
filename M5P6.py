from pymongo import MongoClient, collection


def update_mrecs():
    try:
        client = MongoClient("mongodb://localhost:27017/")
        db = client["SchoolDB"]
        collection = db["Students"]

        search_criteria = {"year" : 2026}

        update_logic = {
            '$set' : {
                "course" : "Applied Sciences",
                "status" : "Senior"
            }
        }
        result = collection.update_many(search_criteria, update_logic)
        return result.modified_count, result.matched_count
    except Exception as e:
        print(f"An Error Occured", e)

modified_count, matched_count = update_mrecs()
print(f"Documents found: {matched_count}")
print(f"Documents updated: {modified_count}")

