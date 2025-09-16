from .config import employees_collection, user_collection
from bson import ObjectId
from pymongo.errors import DuplicateKeyError
from .utils import serialize_docs, serialize_doc 
from datetime import datetime
from passlib.context import CryptContext


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def create_user(user: dict):
    user['password'] = pwd_context.hash(user['password'])
    if user_collection.find_one({"username": user["username"]}):
        return None
    user_collection.insert_one(user)
    return user

def authenticate_user(username: str, password: str):
    user = user_collection.find_one({"username": username})
    if not user or not pwd_context.verify(password, user["password"]):
        return None
    return user


# Create Employee
def create_employee(employee: dict):
    # Convert joining_date → datetime before inserting
    if employees_collection.find_one({"employee_id": employee["employee_id"]}):
        return None  # already exists
    
    if "joining_date" in employee and employee["joining_date"]:
        employee["joining_date"] = datetime.combine(employee["joining_date"], datetime.min.time())

    employees_collection.insert_one(employee)
    return serialize_doc(employee)

# Get Employee by ID
def get_employee(employee_id: str):
    emp = employees_collection.find_one({"employee_id": employee_id})
    return serialize_doc(emp)

# Update Employee
def update_employee(employee_id: str, update_data: dict):
    if "joining_date" in update_data and update_data["joining_date"]:
        update_data["joining_date"] = datetime.combine(update_data["joining_date"], datetime.min.time())
        print(update_data["joining_date"])

    result = employees_collection.update_one(
        {"employee_id": employee_id},
        {"$set": update_data}
    )
    return result.modified_count > 0

# Delete Employee
def delete_employee(employee_id: str):
    result = employees_collection.delete_one({"employee_id": employee_id})
    return result.deleted_count > 0

# List Employees by Department with Pagination
def list_by_department(department: str, skip: int = 0, limit: int = 1):
    print(skip, limit)
    employees = (
        employees_collection.find({"department": department})
        .sort("joining_date", -1)
        .skip(skip)
        .limit(limit)
    )
    return serialize_docs(employees)


# Average Salary by Department (Aggregation)
def avg_salary_by_department():
    pipeline = [
        {"$group": {"_id": "$department", "avg_salary": {"$avg": "$salary"}}},
        {"$project": {"_id": 0, "department": "$_id", "avg_salary": 1}}
    ]
    return list(employees_collection.aggregate(pipeline))

# Search Employees by Skill
def search_by_skill(skill: str):
    employees = employees_collection.find({
        "skills": {"$regex": f"^{skill}$", "$options": "i"}
    })
    return serialize_docs(employees)
