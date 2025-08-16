from fastapi import Request
import time

async def middleware(request: Request, call_next):
    start_time = time.time()

    response = await call_next(request)

    total_time = time.time() - start_time

    logMessage = {
        f"{request.method}, {request.url}, {response.status_code}, total time: {total_time:.2f}s"
    }

    print(logMessage)

    return response