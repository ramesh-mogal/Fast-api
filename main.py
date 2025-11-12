from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello():
    return {'message':'hello world'}

@app.get("/about")
def about():
    return {'message':'campusx is an educatinal program where u can learn all AI'}