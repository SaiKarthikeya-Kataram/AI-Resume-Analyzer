
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

from flask import request


# ==========================================
# RATE LIMITER
# ==========================================

limiter = Limiter(
    key_func=get_remote_address,
    default_limits=[],
    storage_uri="memory://",
    headers_enabled=True
)


# ==========================================
# SECURITY RESPONSE HEADERS
# ==========================================

def add_security_headers(response):

    response.headers["X-Content-Type-Options"] = "nosniff"

    response.headers["X-Frame-Options"] = "DENY"

    response.headers["Referrer-Policy"] = "no-referrer"

    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; "
        "script-src 'self'; "
        "style-src 'self'; "
        "img-src 'self' data:; "
        "object-src 'none'; "
        "frame-ancestors 'none'; "
        "base-uri 'self'; "
        "form-action 'self'"
    )

    if request.endpoint != "static":

        response.headers["Cache-Control"] = "no-store"

    return response
