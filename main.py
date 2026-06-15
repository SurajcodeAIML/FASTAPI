# 1st file
from fastapi import FastAPI, Body        #>>this is the input statement

# app = FastAPI()
# @app.get("/")
# def read_root():
#     return {"message": "Hello, FastAPI!"}
#
# #2 now creating another file:
# @app.post("/greet")
# def greet_user(name: str):
#     return {"message": "Hello, " + name + "!"}

#starting from here 1####
#at first do
# 1)pip install "fastapi[standard]"    >>to install fast api
# 2)fastapi dev main.py                >> to run the command of main.py
## from this to be continue in introduction.txt

#creating variable.

app = FastAPI()                 #>need to create the object.

TODOS = [
    {"title":"Task 1","description":"My Task 1","is_completed":False},
    {"title":"Task 2","description":"My Task 2","is_completed":False},
    {"title":"Task 3","description":"My Task 3","is_completed":False},
    {"title":"Task 4","description":"My Task 4","is_completed":False},
]





@app.get("/")                 #this is get API, hamilai end point dina parcha, so initial end point blank diye maile.
def hello_world():              #creating function
    return "hello world"        #it is normal function, so to use this or convert in
                                #api we use app decorator.

@app.get("/todos/all")          #using decorator and keep todos and keeping endpoint all.
def get_all_todos():          #again creating get API & creating functions.
    return TODOS              #we are trying to get all that Todos so directly return garchau.



@app.post("/todos/create")          #>>using decorator, post API, end point is "todos/create"
def create_todo(new_todo=Body()):    #small bracket ma body lai access garna auta argument
                                     #chahincha:new_todo,body ka bata aucha bhanda mathi import ma rakhni
    TODOS.append(new_todo)           #>>hamilai jun new_todo ako cha teslai todos ko bhitra insert garnuparcha.
    return {"message":"success"}

