from flask import Flask

def create_app():
    app = Flask(__name__)

    @app.route("/")
    def home():
        return {
            "message": "Hello from Jenkins Demo App!"
        }

    @app.route("/health")
    def health():
        return {
            "status": "UP"
        }

    return app
