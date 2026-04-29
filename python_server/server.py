from fastapi import FastAPI
import uvicorn

from datetime import datetime


app = FastAPI()


@app.get("/get")
async def root():
    return str(datetime.now())


@app.post("/post")
async def create_post(key_value):
    return str(key_value)


if __name__ == "__main__":
    print("Docks : http://localhost:8000/docs")

    uvicorn.run(
        "server:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )