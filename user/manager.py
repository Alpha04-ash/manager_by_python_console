import hashlib

class UserManager:
    def __init__(self):
        # Dictionary to store users: {username: hashed_password}
        self.users = {}
        self.logged_in_users = set()

    def _hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def register(self, username, password):
        if username in self.users:
            return False, f"User '{username}' already exists."
        
        self.users[username] = self._hash_password(password)
        return True, f"User '{username}' registered successfully."

    def login(self, username, password):
        if username not in self.users:
            return False, "User not found."
        
        if self.users[username] == self._hash_password(password):
            self.logged_in_users.add(username)
            return True, f"Welcome back, {username}!"
        
        return False, "Invalid password."

    def logout(self, username):
        if username in self.logged_in_users:
            self.logged_in_users.remove(username)
            return True
        return False

    def is_logged_in(self, username):
        return username in self.logged_in_users

    def get_users(self):
        return list(self.users.keys())
