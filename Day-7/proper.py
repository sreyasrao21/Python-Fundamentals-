from pydantic import BaseModel
from fastapi import FastAPI

app = FastAPI()

class userResponse(BaseModel):
    name:str
    age:int

class userRequest(BaseModel):
    name: str
    age: int
    password: str

@app.post('/userSignUp', response_model = userResponse)
def set_user(user: userRequest):
    return{
        "name": user.name,
        "age": user.age
    }