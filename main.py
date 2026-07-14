from fastapi import FastAPI
from pydantic import BaseModel


app=FastAPI()

toto_list=[]

class cTodo(BaseModel):
    id:int
    title:str
    pages:int

# create data

@app.post("/list")
def create_todo(t:cTodo):
    toto_list.append(t)
    return{
     "message":"Data Added","Data":t
    }

# read data

@app.get("/list")
def read():
    return toto_list

@app.put("/list/{todo_id}")
def update_todo(todo_id:int,updated_todo:cTodo):
    for i,x in enumerate(toto_list):
        if todo_id==x.id:
            toto_list[i]=updated_todo
            return {
                "message":"Data Updated"
            }
    
    return {
        "message": "Error Todo Not Found"
    }

@app.delete("/list/{todo_id}")
def del_todo(todo_id:int):
    for i,x in enumerate(toto_list):
        if todo_id==x.id:
            dele = toto_list.pop(i)
            return{
                "message": "Deleted Todo" , "Data":dele
            }

