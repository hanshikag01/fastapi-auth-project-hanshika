from fastapi import FastAPI, Header
from auth import create_access_token, verify_token
from database import users

app = FastAPI()

@app.get("/")
def home():
    return {"message": "FastAPI Auth Project"}

@app.post("/login")
def login(username: str, password: str):

    user = users.get(username)

    if not user or user["password"] != password:
        return {"message": "Invalid Credentials"}

    token = create_access_token(
        {
            "sub": username,
            "role": user["role"]
        }
    )

    return {"token": token}

@app.get("/admin")
def admin():
    return {"message": "Welcome Admin"}

if __name__ =="__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1",port=8000)  