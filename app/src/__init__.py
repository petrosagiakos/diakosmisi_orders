from flask import Blueprint

api = Blueprint("src", __name__)

from app.src import routes
