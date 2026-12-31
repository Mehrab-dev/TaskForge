
from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from contextlib import asynccontextmanager

from app.shared.exceptions.exceptions import AppException
from app.shared.exceptions.exception_handlers import app_exception_handler, global_exception_handler, validation_exception_handler
from app.core.logging import get_logger


logger = get_logger(__name__)


app = FastAPI()


app.add_exception_handler(AppException, app_exception_handler)
app.add_exception_handler(Exception, global_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)



@app.get("/health")
async def health_check():
    return {"message": "ok"}