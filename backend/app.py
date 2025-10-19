from flask import Flask, jsonify
from flask_cors import CORS

#server creation
app=Flask(__name__)
CORS(app)  #enabled cross origin to access from frontend
@app.route('/api')

def hello():
    return jsonify(message="Hello from python backend ")

if __name__== '__main__ ':
    app.run(host='0.0.0.0', port=5000)

    