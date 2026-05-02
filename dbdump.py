
import pymongo
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure


# def get_next_order_id():
#     try:
#         client = MongoClient("mongodb://localhost:27017/")
#         db = client["BusinessAnalytics"]
#
#         # We use $setOnInsert to set the starting point only if the document is created now.
#         ret = db.counters.find_one_and_update(
#             {"_id": "order_id"},
#             {
#                 "$inc": {"seq": 1},
#                 "$setOnInsert": {"seq": 5001}
#             },
#             upsert=True,
#             return_document=True
#         )
#         return ret["seq"]
#     except Exception as e:
#         print("An error occurred:", e)
#         return None

def insert_multiple_records():
    try:
        client = MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=1000)

        db = client["BusinessAnalytics"]
        collection = db["orders"]

        orders_data = [
        {
            "order_id": 5001,
            "product": "Laptop",
            "category": "Electronics",
            "quantity": 2,
            "unit_price": 1200,
            "discount": 0.1,
            "date": "2026-01-15T10:00:00Z",
            "store_location": "New York"
        },
        {
            "order_id": 5002,
            "product": "Desk Chair",
            "category": "Furniture",
            "quantity": 5,
            "unit_price": 200,
            "discount": 0.0,
            "date": "2026-01-16T14:30:00Z",
            "store_location": "London"
        },
        # New Diverse Data
        {
            "order_id": 5003,
            "product": "Monitor",
            "category": "Electronics",
            "quantity": 10,
            "unit_price": 300,
            "discount": 0.15,
            "date": "2026-01-17T09:15:00Z",
            "store_location": "New York"
        },
        {
            "order_id": 5004,
            "product": "Bookshelf",
            "category": "Furniture",
            "quantity": 1,
            "unit_price": 450,
            "discount": 0.05,
            "date": "2026-01-18T11:00:00Z",
            "store_location": "London"
        },
        {
            "order_id": 5005,
            "product": "Espresso Machine",
            "category": "Appliances",
            "quantity": 3,
            "unit_price": 800,
            "discount": 0.2,
            "date": "2026-01-19T16:45:00Z",
            "store_location": "Paris"
        },
        {
            "order_id": 5006,
            "product": "Smartphone",
            "category": "Electronics",
            "quantity": 20,
            "unit_price": 900,
            "discount": 0.1,
            "date": "2026-01-20T13:00:00Z",
            "store_location": "New York"
        },
        {
            "order_id": 5007,
            "product": "Dining Table",
            "category": "Furniture",
            "quantity": 1,
            "unit_price": 1500,
            "discount": 0.1,
            "date": "2026-01-21T10:30:00Z",
            "store_location": "Paris"
        },
        {
            "order_id": 5008,
            "product": "Air Purifier",
            "category": "Appliances",
            "quantity": 4,
            "unit_price": 150,
            "discount": 0.0,
            "date": "2026-01-22T08:00:00Z",
            "store_location": "London"
        },
        {
            "order_id": 5009,
            "product": "Keyboard",
            "category": "Electronics",
            "quantity": 50,
            "unit_price": 50,
            "discount": 0.25,
            "date": "2026-01-23T15:20:00Z",
            "store_location": "New York"
        },
        {
            "order_id": 5010,
            "product": "Desk Lamp",
            "category": "Furniture",
            "quantity": 15,
            "unit_price": 45,
            "discount": 0.0,
            "date": "2026-01-24T17:10:00Z",
            "store_location": "London"
        }
        ]

        result = collection.insert_many(orders_data)
        print("Successfully inserted {} records".format(len(result.inserted_ids)))
        print("List of generated IDs by MongoDb:")
        for doc_id in result.inserted_ids:
            print(f"- {doc_id}")

        # Create a unique index on roll_no
        collection.create_index([("order_id", pymongo.ASCENDING)], unique=True)

    except Exception as e:
        print("An error occured", e)

if __name__ == '__main__':
    insert_multiple_records()

