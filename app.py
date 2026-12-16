import os
from flask import Flask
app = Flask(__name__)
# Sprawdzenie cache
@app.route('/')
def hello():
    return os.getenv("APP_MESSAGE", "Hello World!")

if __name__ == '__main__':
    app.run(host='0.0.0.0')
