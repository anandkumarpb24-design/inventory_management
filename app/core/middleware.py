import time
import logging
from uuid import uuid4
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse
from jose import JWTError
from app.core.security import decode_token
from app.core.logging_config import logger

# logging.basicConfig(
#     level=logging.INFO,
#     format="%(asctime)s - %(levelname)s - %(message)s",
# )

# logger = logging.getLogger("inventory_app")


class AppMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next):
        
        correlation_id = str(uuid4())
        request.state.correlation_id = correlation_id

        start_time = time.time()

        logger.info(
            f"[{correlation_id}] {request.method} {request.url.path} - Started"
        )

    
        auth_header = request.headers.get("Authorization")

        if auth_header:
            try:
                token = auth_header.split(" ")[1]
                payload = decode_token(token)

                if payload:
                    logger.info(
                        f"[{correlation_id}] Authenticated user: {payload.get('sub')}"
                    )
                else:
                    logger.warning(
                        f"[{correlation_id}] Invalid token"
                    )

            except Exception:
                logger.warning(
                    f"[{correlation_id}] Malformed Authorization header"
                )

        try:
            response: Response = await call_next(request)

        except Exception as e:
            logger.error(
                f"[{correlation_id}] Unhandled Error: {str(e)}"
            )
            return JSONResponse(
                status_code=500,
                content={"detail": "Internal Server Error"},
            )

        process_time = time.time() - start_time

        response.headers["X-Correlation-ID"] = correlation_id
        response.headers["X-Process-Time"] = f"{process_time:.4f}s"

        logger.info(
            f"[{correlation_id}] Completed in {process_time:.4f}s "
            f"Status: {response.status_code}"
        )

        return response
