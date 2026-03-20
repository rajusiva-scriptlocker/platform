from flask import Flask, request, jsonify
from flask_cors import CORS
import bcrypt

app = Flask(__name__)
CORS(app)

# Temporary database (list)
users = []
@app.route('/')
def home():
    return "ScriptLocker API is running! 🚀"


# REGISTER API
@app.route('/register', methods=['POST'])
def register():

    data = request.json

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")
    role = data.get("role")

    # Check if email already exists
    for user in users:
        if user["email"] == email:
            return jsonify({"message": "Email already registered"}), 400

    # Encrypt password
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

    # Save user
    user = {
        "name": name,
        "email": email,
        "password": hashed_password.decode('utf-8'),
        "role": role
    }

    users.append(user)

    return jsonify({
        "message": "Registration successful",
        "user": {
            "name": name,
            "email": email,
            "role": role
        }
    })


if __name__ == "__main__":
    app.run(debug=True, port=5001)