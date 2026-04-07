from pymongo import MongoClient

# Connect to MongoDB (replace with your MongoDB URI)
MONGO_DETAILS = "mongodb+srv://m85287000_db_user:qdxKQnrEHkRNzSxr@cluster0.lno5arm.mongodb.net/"
client = MongoClient(MONGO_DETAILS)

db = client.fastapi_db
collection = db.items  # This is your collection
