
from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from typing import cast

from app.shared.exceptions.exceptions import AppException




def app_exception_handler(
    request: Request,
    exc: Exception
) -> JSONResponse:
    exc = cast(AppException, exc)
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "status_code": exc.status_code,
            "message": exc.message
        }
    )



def global_exception_handler(
    request: Request,
    exc: Exception
) -> JSONResponse:
    return JSONResponse(
        status_code=500,
        content={
            "status_code": 500,
            "message": "Internal server error"
        }
    )



def validation_exception_handler(
    request: Request,
    exc: Exception
) -> JSONResponse:
    exc = cast(RequestValidationError, exc)
    return JSONResponse(
        status_code=422,
        content={
            "status_code": 422,
            "message": "Validation error"
        }
    )