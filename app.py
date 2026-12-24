from flask import Flask
from dotenv import load_dotenv

from routes.map_routes import map_bp

load_dotenv()

app = Flask(__name__)

app.register_blueprint(map_bp)

if __name__ == "__main__":
    app.run(debug=True)