import random
from typing import Literal, Optional

from fastapi import FastAPI, HTTPException, Response, status
from pydantic import BaseModel, Field

app=FastAPI()

class message(BaseModel):
    id : Optional[int]= None
    role : Literal["user", "assistant"]
    content:str

class chats(BaseModel):
    chat_id: Optional[int]= None
    title : str
    messages:list[message]=Field(default_factory=list)

my_chats = [
    {
        "chat_id": 1,
        "title": "Learning FastAPI",
        "messages": [
            {"id": 1, "role": "user", "content": "What is FastAPI?"},
            {"id": 2, "role": "assistant", "content": "FastAPI is a Python framework for building APIs."},
            {"id": 3, "role": "user", "content": "How do I install it?"},
            {"id": 4, "role": "assistant", "content": "Run pip install fastapi uvicorn."}
        ]
    },
    {
        "chat_id": 2,
        "title": "Learning Docker",
        "messages": [
            {"id": 1, "role": "user", "content": "What is Docker?"},
            {"id": 2, "role": "assistant", "content": "Docker is a platform for containerizing applications."},
            {"id": 3, "role": "user", "content": "What is a Docker image?"},
            {"id": 4, "role": "assistant", "content": "A template used to create containers."}
        ]
    },
    {
        "chat_id": 3,
        "title": "Transformer Architecture",
        "messages": [
            {"id": 1, "role": "user", "content": "What is self-attention?"},
            {"id": 2, "role": "assistant", "content": "It allows tokens to gather information from other tokens."},
            {"id": 3, "role": "user", "content": "What are Q, K and V?"},
            {"id": 4, "role": "assistant", "content": "Query, Key and Value matrices."}
        ]
    },
    {
        "chat_id": 4,
        "title": "PostgreSQL Basics",
        "messages": [
            {"id": 1, "role": "user", "content": "What is PostgreSQL?"},
            {"id": 2, "role": "assistant", "content": "An open-source relational database management system."},
            {"id": 3, "role": "user", "content": "What is a foreign key?"},
            {"id": 4, "role": "assistant", "content": "A key that establishes a relationship between tables."}
        ]
    },
    {
        "chat_id": 5,
        "title": "Agentic AI",
        "messages": [
            {"id": 1, "role": "user", "content": "What is an AI agent?"},
            {"id": 2, "role": "assistant", "content": "A system that takes actions to achieve a goal."},
            {"id": 3, "role": "user", "content": "What is tool calling?"},
            {"id": 4, "role": "assistant", "content": "It allows LLMs to request external function execution."}
        ]
    }
]

@app.get("/chats")
def get_chats():
    return {"message": my_chats}

@app.post("/chats", status_code=status.HTTP_201_CREATED)
def post_chats(newchat:chats):
    newchat_dict=newchat.dict()
    newchat_dict["chat_id"]=random.randrange(1, 100000000000000000000)
    my_chats.append(newchat_dict)
    return {"message": newchat_dict}

def find_id(id):
    for i in my_chats:
        if i["chat_id"]==id:
            return i

@app.get("/chats/{id}")
def id_chats(id : int , response : Response):
    chat=find_id(id)
    if not chat:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND , detail=f"chat wih {id} not exists")
    return {"post detail": f"post {id}{chat}"}

def find_index(post_id: int):
    for i, p in enumerate(my_chats):
        if p["chat_id"] == post_id:
            return i
    return None

@app.put("/chats/{id}")
def update_chat(id: int, chat:chats):
    index=find_index(id)
    if index ==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"{id }not found ")
    chat_dict=chat.dict()
    chat_dict["chat_id"]= id
    my_chats[index]=chat_dict
    return {"data": chat_dict}

@app.delete("/chats/{id}", status_code=status.HTTP_204_NO_CONTENT)
def dedlete_chat(id: int ):
    index=find_index(id)
    if index ==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"{id }not found ")
    my_chats.pop(index)
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@app.post("/chats/{id}/messages")
def add_message(id : int ,messages : message):
    index=find_index(id)
    if index ==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"{id }not found ")
    message_dict=messages.dict()
    message_dict["id"]=random.randrange(1, 100000000000000000000000)
    my_chats[index]["messages"].append(message_dict)
    return {"data": message_dict}
