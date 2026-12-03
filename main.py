from flask import Flask

app = Flask(__name__)


@app.get("/")
def hola_mundo():
    return "Hola Mundo"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
