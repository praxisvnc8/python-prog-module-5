from pymongo import MongoClient

def delete_single():
    try:
        client = MongoClient("mongodb://localhost:27017/")
        db = client["SchoolDB"]
        collections = db['Students']

        target_filter = {'roll_no':102}

        result = collections.delete_one(target_filter)

        if result.deleted_count > 0:
            print("Deleted one record successfully !!!")
        else:
            print("No document found matching the criteria")

        client.close()
    except Exception as e:
        print("An Error Occurred", e)

if __name__ == "__main__":
    delete_single()