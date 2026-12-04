"""REST API endpoints and JSON response handling."""

from flask import Blueprint


# API routes will use the /api prefix.
api_bp = Blueprint("api", __name__, url_prefix="/api")