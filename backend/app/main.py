from fastapi import FastAPI
from app.routes.V1.health import router as health_router
from app.routes.V1.tasks_router import router as tasks_router
from app.core.dependencies import engine
from app.models.models import Base

app = FastAPI(title="Task Management API")

app.include_router(health_router)



# Ensure MariaDB tables are created on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task Management System")

# Register the router with a V1 prefix
app.include_router(tasks_router)