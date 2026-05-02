import pymongo
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

def update_student_record():
    try:
        client = MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=5000)
        db = client["SchoolDB"]
        collection = db["Students"]

        filter_criteria = {"roll_no": 106}

        new_values = {"$set": {"course": "Journalism"}}

        result = collection.update_one(filter_criteria, new_values)

        if result.matched_count > 0:
            print("Successfully Matched The Document !")
            if result.modified_count > 0:
                print("Successfully Modified The Document !")
            else:
                print("The Document Was Already Modified !")
        else:
            print("No document found with that Roll No. !")

    except ConnectionFailure:
        print("Error Connecting to the MongoDB Server")
    except Exception as e:
        print(f"An Error Occured", e)

if __name__ == "__main__":
    update_student_record()