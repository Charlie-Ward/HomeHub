from fastapi import FastAPI

app = FastAPI(title="Home Hub")

@app.get("/")
async def root():
    return {"status": "Home Hub is running!"}