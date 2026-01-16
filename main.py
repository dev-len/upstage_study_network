import time
from fastapi import FastAPI, Request
from app.core.logging import logger
from app.api.route.user_router import router as user_router

app = FastAPI()

app.include_router(user_router)

@app.get("/")
def main():
    logger.info("메인 엔드포인트 호출")
    return {"message": "Hello World"}


# 요청/응답 로깅 미들웨어

@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    logger.info(
        f"요청 시작 | {request.method} {request.url.path} | "
        f"Client: {request.client.host if request.client else 'unknown'}"
    )
    
    response = await call_next(request)
    process_time = time.time() - start_time
    logger.info(
        f"요청 완료 | {request.method} {request.url.path} | "
        f"Status: {response.status_code} | "
        f"처리 시간: {process_time:.3f}s"
    )
    
    response.headers["X-Process-Time"] = str(process_time)

    return response
