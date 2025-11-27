from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.api import contacts_api
from app.core.config import settings
from app.db import models, database

# Create database tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# Global exception handler to hide internal errors (requirement 6)
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    # Log the error internally here if logging was set up
    return JSONResponse(
        status_code=500,
        content={"message": "Internal Server Error"},
    )

app.include_router(contacts_api.router, prefix=f"{settings.API_V1_STR}/contacts", tags=["contacts"])

@app.get("/")
def root():
    return {"message": "Welcome to Agenda Backend API"}
