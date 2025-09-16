from fastapi import FastAPI
from .routes import router

app = FastAPI(title="Employee Management API")

# Include routes
app.include_router(router)
