from fastapi import APIRouter, HTTPException, Query, Depends
from .models import Employee, UpdateEmployee
from . import apis
from .auth import create_access_token, get_current_user
from .models import User, UserLogin

router = APIRouter()


@router.post("/register")
def register(user: User):
    created = apis.create_user(user.model_dump())
    if not created:
        raise HTTPException(status_code=400, detail="Username already exists")
    return {"message": "User registered successfully"}

@router.post("/token")
def login(user: UserLogin):
    auth_user = apis.authenticate_user(user.username, user.password)
    if not auth_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token(data={"sub": user.username})
    return {"access_token": token, "token_type": "bearer"}


# 1. Create Employee
@router.post("/employees")
def create_employee(employee: Employee, user: str = Depends(get_current_user)):
    print('checking user..')
    created = apis.create_employee(employee.model_dump())
    if not created:
        raise HTTPException(status_code=400, detail="Employee ID already exists")
    return {"message": "Employee created successfully", "employee": created}

# 6. Average Salary by Department
@router.get("/employees/avg-salary")
def avg_salary():
    return apis.avg_salary_by_department()

# 7. Search Employees by Skill
@router.get("/employees/search")
def search_employees_by_skill(skill: str = Query(..., description="Skill to search for")):
    employees = apis.search_by_skill(skill)
    if not employees:
        return {"message": f"No employees found with skill: {skill}"}
    return employees

# 2. Get Employee by ID
@router.get("/employees/{employee_id}")
def get_employee(employee_id: str):
    emp = apis.get_employee(employee_id)
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    return emp

# 3. Update Employee
@router.put("/employees/{employee_id}")
def update_employee(employee_id: str, update: UpdateEmployee):
    updated = apis.update_employee(employee_id, update.model_dump(exclude_unset=True))
    if not updated:
        raise HTTPException(status_code=404, detail="Employee not found or no changes")
    return {"message": "Employee updated successfully"}

# 4. Delete Employee
@router.delete("/employees/{employee_id}")
def delete_employee(employee_id: str):
    deleted = apis.delete_employee(employee_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Employee not found")
    return {"message": "Employee deleted successfully"}

# 5. List Employees by Department (with pagination)
@router.get("/employees")
def list_by_department(
    department: str,
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(2, ge=1, le=100, description="Number of records to return")
):
    employees = apis.list_by_department(department, skip, limit)
    return employees


