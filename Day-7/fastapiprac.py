'''
REST -> representational state transfer
FASTAPI was designed to build efficient rest api's
fastapi is one of the fastest python frameworks

Think of FastAPI as a receptionist.
You give the receptionist a list:
Room 101 → John
Room 102 → Sarah
Room 103 → Mike
The receptionist doesn't call John, Sarah, or Mike immediately.
They just remember:
"If someone asks for Room 101, send them to John."
FastAPI does the same:
URL → Function

app is the thing that:
stores routes
handles requests
generates documentation
manages the API

http://127.0.0.1:8000/docs -> fastapi automatically creates an interactive documentation (swaggerUI)
using this we can:
    see all endpoints
    test requests
    send data
    see responses

-> path parameter = variable part of the url, it is enclosed in {}.

-> type hints def get_user(user_id : int) because by default everything is string
    in normal python, type hints are not mandated
    but fastapi builds the api using these literals thus, it is mandated heavily by fastapi
    fastapi on its own converts the data type, validates the data and provides documentation

-> declaration of api routes matter, because the routes are matched from top to bottom, thus placing the api calls is important

-> Query parameter:
    they are additional queries sent after a ? in the url
    multiple query parameters are added using &. ex: limit=10&sort=price
    They get automatically parsed by fast api, don't need to create new routes
    Yet we are required to declare the arguments in the function

-> we send a data payload with the post request, this is done using pydantic model, it can be done using dataclasses as well but dataclasses lack type validation and other helpful features
so we use pydantic model
->pydantic model -> python class that describes what data should look like : sets the blueprint for the message template

-> in pydantic model if nothing is mentioned default then it is required field, where as if we want it to be optional, we have to
   explicity declare it as optional using Optional which is found in the typing library
-> fastapi uses pydantic models to validate and structure data

->pydantic models are also used for responses using response_model, so that data is sent back also in a checked manner
-> response model doesn't throw error when we are passing extra arguments it js silently drops them and only returns the parameters present in the pydantic model

'''

from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

users = ["Alice" , "Bob"]

@app.get('/')
def home():
    return {"message":"hello"}
# this becomes home = app.get('/')home() -> fastapi remembers what path is a decorator for what function, based on this api calls get made

@app.get('/users')
def get_users():
    return users

@app.get('/users/{user_id}')
def get_user(user_id : int):
    return users[user_id]

# we can also have multiple variables in the path
@app.get('/user/{user_id}/post/{post_id}')
def get_post(
    user_id : int,
    post_id : int
) :
    return {
        "userId" : user_id,
        "postId" : post_id
    }

@app.get('/products/')
def get_products(
    limit : int = 20,
    sort: bool = False,
    category: str | None = None
) :
    return {
        "limit": limit,
        "sort":sort,
        "category":category
    }

class Animal(BaseModel):
    name: str
    breed: str
    age: Optional[int] = None # this is the optional field in the payload

@app.post('/animal/')
def create_animal(animal : Animal):
    return animal

class resp(BaseModel):
    name:str
    age:int

# response_model = list[resp] says fast api that response is a list of objects where in all the objects are of type resp

@app.get('/something/',response_model = resp)
def get_something():
    return {
        "name":"Sreyas Rao",
        "age":20,
        "password":"PASSWORD"
    }
