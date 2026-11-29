from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.api.v1.users import router as users_router
from app.exceptions import AppError
from app.schemas.user import APIError

app = FastAPI(title="OrderBook Backend", version="0.1.0")

app.include_router(users_router, prefix="/api/v1")


@app.exception_handler(AppError)
async def app_error_handler(request: Request, exc: AppError):
    return JSONResponse(
        status_code=exc.status_code,
        content=APIError(success=False, message=exc.message).model_dump(),
    )


@app.exception_handler(RequestValidationError)
async def validation_error_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content=APIError(
            success=False, message="Validation error", errors=exc.errors()
        ).model_dump(),
    )


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
