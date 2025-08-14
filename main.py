from fastapi import FastAPI
app=FastAPI()
user=[
    {
    "id":1,
    "name":"Alice",
    "Role":"Developer"
    },
     {
    "id":2,
    "name":"Bob",
    "Role":"Tester"
    }
]
@app.get("/details")
def task():
    return user