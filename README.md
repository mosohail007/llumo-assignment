# LLUMO AI - Full Stack JS Assignment

This repository contains the completed assignment for the **Junior SDE - Full Stack JS** position at **LLUMO AI**.  
All required tasks and the optional task have been implemented successfully.

---

## 🚀 Features Implemented

### ✅ Core Tasks
1. **Employee API (CRUD Operations)**
   - Create, Read, Update, Delete employees.
   - Uses MongoDB for data storage.
   - Implemented with FastAPI.

2. **Partial Update (PATCH) Support**
   - Employees can be updated partially (e.g., only salary or department).

3. **Authentication**
   - JWT-based authentication implemented.
   - User login and token generation.

4. **Error Handling**
   - Proper status codes for invalid requests.
   - Exception handling with meaningful error messages.

5. **Environment Configuration**
   - `.env` file support for sensitive credentials (MongoDB URI, JWT secret).

---

### 🌟 Optional Task
- **Frontend Integration**
  - Built a simple frontend to interact with the API.
  - Users can add and view employees.
  - Authentication flow integrated.

---

## 🛠️ Tech Stack
- **Backend:** FastAPI (Python)
- **Database:** MongoDB
- **Authentication:** JWT
- **Frontend (Optional):** React.js
- **Other Tools:** Pydantic, dotenv, Git

---

📌 API Endpoints

POST /register → Register new user

POST /login → Login and get JWT

POST /employees → Add employee

GET /employees/{id} → Get employee details

PUT /employees/{id} → Update employee (full)

PATCH /employees/{id} → Update employee (partial)

DELETE /employees/{id} → Delete employee
