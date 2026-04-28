from pymongo import MongoClient
import os
from dotenv import load_dotenv

# load .env file
load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")

client = MongoClient(MONGO_URI)
db = client["chat_app"]

users_col = db["users"]
conversations_col = db["conversations"]
messages_col = db["messages"]
documents_col = db["documents"]