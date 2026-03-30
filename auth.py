import json
import hashlib

def load_users():
    try:
        with open("users.json") as f:
            return json.load(f)
    except:
        return {}

def save_users(users):
    with open("users.json", "w") as f:
        json.dump(users, f)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username, password):
    users = load_users()

    if username in users:
        return False

    users[username] = hash_password(password)
    save_users(users)
    return True

def login_user(username, password):
    users = load_users()

    if username not in users:
        return False

    return users[username] == hash_password(password)