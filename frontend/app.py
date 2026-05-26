
from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return '<h1>Frontend (Python Flask)</h1><p>Welcome to frontend service.</p>'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000)
