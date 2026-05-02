from pymongo import MongoClient

def aggregate_orders():
    try:
        client = MongoClient("mongodb://localhost:27017/")
        db = client["BusinessAnalytics"]
        collection = db["orders"]

        # create a data pipeline
        pipeline = [
            {
                # calculating the effective price for each document
                # revenue = (price * quantity) * (1 - discount)
                "$project": {
                    "category" : 1,
                    "quantity" : 1,
                    "revenue" : {
                        "$multiply" : [
                            {"$multiply" : ["$unit_price", "$quantity"]},
                            {"$subtract": [1, "$discount"]}
                        ]
                    }
                }
            },
            {
                # Stage 2: Grouping and Accumulation
                "$group": {
                    "_id": "$category",  # Group key
                    "total_revenue": {"$sum": "$revenue"},
                    "avg_order_value": {"$avg": "$revenue"},
                    "total_items_sold": {"$sum": "$quantity"},
                    "transaction_count": {"$sum": 1}  # Counts documents per group
                }
            },
            {
                # sort by highest revenue
                "$sort" : {"total_revenue": -1}
            }
        ]

        results = collection.aggregate(pipeline)
        for doc in results:
            print(f"Category: {doc['_id']}")
            print(f"  Total Revenue: ${doc['total_revenue']:,.2f}")
            print(f"  Avg Order Value: ${doc['avg_order_value']:,.2f}")
            print(f"  Items Sold: {doc['total_items_sold']}")
            print(f"  Orders: {doc['transaction_count']}\n")

    except Exception as e:
        print("An error occurred", e)

if __name__ == '__main__':
    aggregate_orders()
