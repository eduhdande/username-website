import os
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Hello! My username website is live!</h1><p>It works!</p>"

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)