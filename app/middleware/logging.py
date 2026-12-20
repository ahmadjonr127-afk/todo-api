import logging
from uuid import uuid4

from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.requests import Request
from starlette.responses import Response

logger = logging.getLogger("todo_api.request")


class RequestLoggingMiddleware(BaseHTTPMiddleware):
    """Assign an X-Request-ID and log incoming HTTP requests and status codes."""

    async def dispatch(
        self,
        request: Request,
        call_next: RequestResponseEndpoint,
    ) -> Response:
        request_id = request.headers.get("X-Request-ID") or str(uuid4())
        request.state.request_id = request_id

        response = await call_next(request)
        response.headers["X-Request-ID"] = request_id

        logger.info(
            "%s %s -> %s [request_id=%s]",
            request.method,
            request.url.path,
            response.status_code,
            request_id,
        )
        return response
