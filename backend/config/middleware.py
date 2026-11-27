"""
Custom Request Logging Middleware for Classroom Demonstrations and Render Live Logs.
Logs incoming HTTP requests, paths, response status codes, client IPs, and execution times,
while strictly avoiding sensitive headers, passwords, and tokens.
"""

import time
import logging

logger = logging.getLogger("config.middleware")


class RequestLoggingMiddleware:
    """
    Middleware that records HTTP traffic details for demonstration in Render/Terminal logs.
    Shows students real-time API communication between the frontend and backend.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.time()

        # Capture request path and method
        method = request.method
        path = request.get_full_path()
        client_ip = self._get_client_ip(request)

        # Process the request through Django's pipeline
        response = self.get_response(request)

        # Compute duration in milliseconds
        duration_ms = round((time.time() - start_time) * 1000, 2)
        status_code = response.status_code

        # Format student-friendly console log
        log_message = (
            f"{method:<6} {path} --> Status: {status_code} | "
            f"Duration: {duration_ms}ms | IP: {client_ip}"
        )

        if status_code >= 500:
            logger.error(log_message)
        elif status_code >= 400:
            logger.warning(log_message)
        else:
            logger.info(log_message)

        return response

    def _get_client_ip(self, request):
        """Extract the client IP address from request headers, honoring proxies like Render."""
        x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
        if x_forwarded_for:
            ip = x_forwarded_for.split(",")[0].strip()
        else:
            ip = request.META.get("REMOTE_ADDR", "unknown")
        return ip
