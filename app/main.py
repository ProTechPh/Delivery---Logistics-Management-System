from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

from app.config import settings
from app.database import connect_to_mongo, close_mongo_connection
from app.routers import couriers, deliveries, routes, tracking
from app.utils.exceptions import NotFoundError, BadRequestError, ConflictError
from app.utils.security import verify_api_token


@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_to_mongo()
    yield
    await close_mongo_connection()


app = FastAPI(
    title=settings.api_title,
    version=settings.api_version,
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.exception_handler(NotFoundError)
async def not_found_handler(request: Request, exc: NotFoundError) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail}
    )


@app.exception_handler(BadRequestError)
async def bad_request_handler(request: Request, exc: BadRequestError) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail}
    )


@app.exception_handler(ConflictError)
async def conflict_handler(request: Request, exc: ConflictError) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail}
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError,
) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={"detail": exc.errors()}
    )


app.include_router(
    couriers.router,
    prefix=settings.api_prefix,
    dependencies=[Depends(verify_api_token)],
)
app.include_router(
    deliveries.router,
    prefix=settings.api_prefix,
    dependencies=[Depends(verify_api_token)],
)
app.include_router(
    routes.router,
    prefix=settings.api_prefix,
    dependencies=[Depends(verify_api_token)],
)
app.include_router(
    tracking.router,
    prefix=settings.api_prefix,
    dependencies=[Depends(verify_api_token)],
)


@app.get("/")
async def root():
    return {
        "message": "Delivery & Logistics Management System API",
        "version": settings.api_version,
        "docs": "/docs",
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}

