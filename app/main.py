from fastapi import  FastAPI , Response, responses , status , HTTPException
from fastapi.params import Body
from pydantic import BaseModel
from typing_extensions import Optional
import random
app = FastAPI()

class Post(BaseModel):
    title:str
    content:str
    published: bool = True
    rating : Optional[int] = None


my_posts= [{"title":"title of post 1 ", "content":"content of the post", "id": 1},
    {"title": " fav foods ", "content": "i like pizza ", "id": 2}]
# path operation
@app.get("/") # / ->path get is a method
async def root():
    return {"message":"hello world"}

@app.get(f"/posts")
def get_post():
    return {"data" :my_posts}


@app.post("/posts", status_code=status.HTTP_201_CREATED)
def create_post(post:Post):
    post_dict=post.dict()
    post_dict["id"]= random.randrange(0, 100000000000000000000)
    my_posts.append(post_dict)
    return {"data":post_dict}

def find_post(id):
    for p in my_posts:
        if p["id"] == id:
            return p

# @app.get("/posts/latest")
# def get_latest():
#     post=my_posts[len(my_posts)-1]
#     return {"details": post}

@app.get("/posts/{id}")
def get_post(id: int, response : Response):
    post=find_post(int(id))
    if not post :
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND , detail= f"post with {id} was not found ")
        # response.status_code=status.HTTP_404_NOT_FOUND
        # return {"message":" post with id not found " }
    return {"post detail ": f"here is the post {id} "}


def find_index(post_id: int):
    for i, p in enumerate(my_posts):
        if p["id"] == post_id:
            return i
    return None

@app.delete("/posts/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id : int):
    index=find_index(id)
    if index is None :
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    my_posts.pop(index)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@app.put("/posts/{id}")
def update_post(id : int , post : Post):
    index=find_index(id)
    if index is None :
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    post_dict=post.dict()
    post_dict["id"] =id
    my_posts[index]=post_dict
    return {"data": post_dict}
