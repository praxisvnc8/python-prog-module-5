from pymongo import MongoClient

def match_prjkt_agr():
    try:
        client = MongoClient("mongodb://localhost:27017/")
        db = client["BusinessAnalytics"]
        collection = db["orders"]

        pipeline = [
            {
                "$match" : {
                    "category" : "Electronics",
                    "quantity" : {"$gt" : 5}# We will filter for "Electronics" with a quantity greater than 5.
                }
            },
            {
                "$project" : {
                    "_id" : 0,
                    "product_name" : "$product",
                    "gross_value" : {
                        "$multiply" : ["$unit_price", "$quantity"]
                    },
                    "store_location": 1
                }
            }
        ]

        results = collection.aggregate(pipeline)

        print("---Reshaped Electronics Orders by (Qty > 5)---")
        for doc in results:
            print(doc)

    except Exception as e:
        print("An error occured", e)

if __name__ =="__main__":
    match_prjkt_agr()