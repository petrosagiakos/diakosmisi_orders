import uuid
import time
import logging
from collections import defaultdict
from datetime import datetime
from flask import request, jsonify, g

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format='[%(asctime)s] %(message)s')

# In-memory storage: {ip: [timestamps]}
request_history = defaultdict(list)
RATE_LIMIT = 200 # requests
RATE_WINDOW = 60  # seconds

def register_middleware(app):

    @app.before_request
    def before_request():
        # Request ID
        g.request_id = request.headers.get('X-Request-ID') or str(uuid.uuid4())
        # Start timer
        g.start_time = time.time()

        # Rate limiting
        ip = request.remote_addr
        now = datetime.now()

        # Clear old timestamps (>1 minute)
        request_history[ip] = [t for t in request_history[ip] if (now - t).total_seconds() <= RATE_WINDOW]

        # Check if rate limit exceeded
        if len(request_history[ip]) >= RATE_LIMIT:
            retry_after = RATE_WINDOW - (now - request_history[ip][0]).total_seconds()
            response = jsonify({
                "error": "Too Many Requests",
                "message": f"Rate limit exceeded. Try again in {int(retry_after)} seconds."
            })
            response.status_code = 429
            response.headers['Retry-After'] = str(int(retry_after))
            return response

        # Add current timestamp
        request_history[ip].append(now)

    @app.after_request
    def after_request(response):
        # Add request ID to response headers
        response.headers['X-Request-ID'] = g.request_id

        # Log request info
        duration_ms = int((time.time() - g.start_time) * 1000)
        logger.info(f"[{g.request_id}] {request.method} {request.path} -> {response.status_code} ({duration_ms}ms)")

        return response
