from fastapi import FastAPI, HTTPException
app = FastAPI()

posts = {}

@app.post("/posts")

def create_post(post_id: int, title: str, content: str):

    if post_id in posts:

        raise HTTPException(status_code=400)

    posts[post_id] = {"title": title, "content": content}

    return {"message": "Post created successfully", "post": posts[post_id]}

@app.get("/posts/{post_id}")

def read_post(post_id: int):

    if post_id not in posts:

        raise HTTPException(status_code=404)

    return posts[post_id]

@app.put("/posts/{post_id}")

def update_post(post_id: int, title: str, content: str):

    if post_id not in posts:

        raise HTTPException(status_code=404)

    posts[post_id] = {"title": title, "content": content}

    return {"message": "Post updated successfully", "post": posts[post_id]}


@app.delete("/posts/{post_id}")

def delete_post(post_id: int):

    if post_id not in posts:

        raise HTTPException(status_code=404)

    deleted_post = posts.pop(post_id)

    return {"message": "Post deleted successfully", "post": deleted_post}
