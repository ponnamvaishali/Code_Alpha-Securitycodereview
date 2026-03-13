import hashlib

username = input("Enter username: ")
password = input("Enter password: ")

stored_password = hashlib.sha256("admin123".encode()).hexdigest()

entered_password = hashlib.sha256(password.encode()).hexdigest()

if username == "admin" and entered_password == stored_password:
    print("Login Successful")
else:
    print("Login Failed")