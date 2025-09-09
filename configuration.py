
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi

uri = "mongodb+srv://0010nidhishs:2PjVZ1FSJowLu3Tm@cluster.vz7db0e.mongodb.net/?retryWrites=true&w=majority&appName=cluster"

# Create a new client and connect to the server
client = MongoClient(uri, server_api=ServerApi('1'))

db = client.todo_db
collection = db["todo_data"]



