from pymongo import MongoClient
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv(dotenv_path=".env")

# Get MongoDB URI from .env
mongo_uri = os.getenv("MONGODB_URI")
print("Mongo URI:", mongo_uri)

# MongoDB connection
client = MongoClient(mongo_uri)
db = client["assessment_db"]  # Database name

# JSON Schema for employees collection
employee_schema = {
    "bsonType": "object",
    "required": ["employee_id", "name", "department", "salary", "joining_date", "skills"],
    "properties": {
        "employee_id": {
            "bsonType": "string",
            "description": "Must be a string and is required"
        },
        "name": {
            "bsonType": "string",
            "description": "Must be a string and is required"
        },
        "department": {
            "bsonType": "string",
            "description": "Must be a string and is required"
        },
        "salary": {
            "bsonType": "double",
            "minimum": 0,
            "description": "Must be a positive number and is required"
        },
        "joining_date": {
            "bsonType": "date",
            "description": "Must be a valid date and is required"
        },
        "skills": {
            "bsonType": "array",
            "items": {"bsonType": "string"},
            "description": "Must be an array of strings"
        }
    }
}

# Apply schema validation
try:
    db.create_collection(
        "employees",
        validator={"$jsonSchema": employee_schema}
    )
    print("✅ Collection created with schema validation.")
except Exception as e:
    if "already exists" in str(e):
        # Modify collection validator if it already exists
        db.command({
            "collMod": "employees",
            "validator": {"$jsonSchema": employee_schema},
            "validationLevel": "moderate"
        })
        print("⚡ Updated existing collection with schema validation.")
    else:
        raise e

# Get collection reference
employees_collection = db["employees"]

# Get collection reference
user_collection = db["user"]

# Ensure unique index on employee_id
employees_collection.create_index("employee_id", unique=True)
