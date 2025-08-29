import random
import time
import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()
client = MongoClient(os.getenv("MONGO_URI"))
db = client["tarim_db"]
collection = db["sensor_data"]

def generate_sensor_data():
    return {
        "ph": round(random.uniform(5.5, 7.5), 2),
        "temperature": round(random.uniform(15, 35), 2),
        "humidity": round(random.uniform(30, 90), 2),
        "rainfall": round(random.uniform(0, 20), 2),  # mm cinsinden
        "potassium": round(random.uniform(100, 400), 2),
        "phosphorus": round(random.uniform(20, 60), 2),
        "nitrogen": round(random.uniform(50, 200), 2),
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }

def simulate():
    while True:
        data = generate_sensor_data()
        collection.insert_one(data)
        print("Veri gönderildi:", data)
        time.sleep(5)

if __name__ == "__main__":
    simulate()
