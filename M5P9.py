from pymongo import MongoClient

def find_with_projection():
    try:
        client = MongoClient("mongodb://localhost:27017/")
        db = client["SchoolDB"]
        collection = db["Students"]

        query_filter = {}

        projection = {
            "name": 1,
            "course": 1,
            "_id": 0
        }

        results = collection.find(query_filter, projection)

        for student in results:
            print(student)

    except Exception as e:
        print('An error occured', e)

if __name__=='__main__':
    find_with_projection()


