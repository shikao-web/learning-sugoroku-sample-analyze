from fastapi import FastAPI
from a2wsgi import WSGIMiddleware

from src.flask_app.routes import flask_app
from src.fastapi_app.routes import api_app

app = FastAPI()

# API
app.mount("/api/v1", api_app)

# Flask
app.mount("/", WSGIMiddleware(flask_app))