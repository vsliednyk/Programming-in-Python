"""Website routes and HTML response handling."""

from flask import Blueprint


# Website routes will be registered using this blueprint.
web_bp = Blueprint("web", __name__)