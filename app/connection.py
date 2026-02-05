import pymongo
import json
import os
from dotenv import load_dotenv
load_dotenv()

MONGO_HOST=os.getenv("MONGO_HOST")
MONGO_PORT=os.getenv("MONGO_PORT")
MONGO_PASS=os.getenv("MONGO_PASS")
MONGO_USER=os.getenv("MONGO_USER")

URI = f"mongodb://{MONGO_USER}:{MONGO_PASS}@{MONGO_HOST}:{MONGO_PORT}"


def get_coll():
    client = pymongo.MongoClient(URI)
    client.admin.command({'ping': 1})
    print("Pinged your deployment. You successfully connected to MongoDB!")
    db = client["db"]
    coll = db["coll"]
    return coll


def init_db(coll):
    with open("data/employee_data_advanced.json") as file:
        file_data = json.load(file)
        coll.insert_many(file_data)
        print("Data loading was successful")




coll = get_coll()