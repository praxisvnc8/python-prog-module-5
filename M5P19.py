from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

try:
    client = MongoClient("mongodb://localhost:27017/")
    db = client["BusinessAnalytics"]
    collection = db["orders"]

    print("Connection Established Successfully!!!")
except ConnectionFailure:
    print("Could not connect to the database, please check if its running.")
except Exception as e:
    print("An error occurred", e)

def get_paginated_results(page_num, page_size):
    skips = (page_num - 1) * page_size

    cursor = collection.find().skip(skips).limit(page_size)

    return list(cursor)

PAGE_SIZE = 3

print("---page 1---")
page_1 = get_paginated_results(1, PAGE_SIZE)
for rec in page_1:
    print(f"ID: {rec['order_id']} | Product: {rec['product']}")

print("\n---page 2---")
page_2 = get_paginated_results(2, PAGE_SIZE)
for rec in page_2:
    print(f"ID: {rec['order_id']} | Product: {rec['product']}")