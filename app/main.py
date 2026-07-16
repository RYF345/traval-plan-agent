from fastapi import FastAPI
from fastapi.responses import JSONResponse

from app.routers import conversation, travel, user


app = FastAPI(
    title="ZhiXing Travel Python API",
    version="0.1.0",
    root_path="/api",
)

app.include_router(user.router, prefix="/user", tags=["user"])
app.include_router(conversation.router, prefix="/conversation", tags=["conversation"])
app.include_router(travel.router, prefix="/travel", tags=["travel"])


@app.exception_handler(ValueError)
def handle_value_error(request, exc: ValueError):
    return JSONResponse(
        status_code=400,
        content={"success": False, "errCode": 400, "errMsg": str(exc), "data": None},
    )


@app.get("/health")
def health_check():
    return {"status": "ok"}
