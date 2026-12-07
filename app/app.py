from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return {
        "environment": os.getenv("ENV"),
        "db_user": os.getenv("DB_USER")
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
