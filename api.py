from fastapi import FastAPI
from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()
client = MongoClient(os.getenv("MONGO_URI"))
db = client["tarim_db"]
collection = db["sensor_data"]

app = FastAPI()

@app.get("/latest")
def get_latest_data():
    latest = collection.find_one(sort=[("_id", -1)])
    if latest:
        latest["_id"] = str(latest["_id"])
    return latest
