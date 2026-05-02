from pymongo import MongoClient

def counting():
    try:
        client = MongoClient("mongodb://localhost:27017/")
        db = client["BusinessAnalytics"]
        collection = db["orders"]

        total_orders = collection.count_documents({})
        print(f"Total number of orders: {total_orders}")

        # total orders based on one condition

        electronics_query = {
            "category": "Electronics"
        }
        electronics_count = collection.count_documents(electronics_query)
        print(f"Total number of Electronics orders: {electronics_count}")

        # total orders based on multiple conditions
        london_large_orders_query = {
            "store_location": "London",
            "quantity": {"$gt": 2}
        }
        large_count = collection.count_documents(london_large_orders_query)
        print(f"Total number of orders in London with > 2 quantity: {large_count}")

    except Exception as e:
        print("An error occured", e)

if __name__ == '__main__':
    counting()