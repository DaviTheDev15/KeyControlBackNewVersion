import os
from flask_cors import CORS
from helpers.application import app

cors_origins = os.getenv("CORS_ORIGINS", "*")
origins = "*" if cors_origins == "*" else [o.strip() for o in cors_origins.split(",")]

cors = CORS(app,
            supports_credentials=True,
            origins=origins,
            allow_headers=["Content-Type", "Authorization"],
            methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"])