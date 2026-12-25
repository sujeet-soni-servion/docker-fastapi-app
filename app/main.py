from fastapi import FastAPI

app = FastAPI(
    title = "Demo FastAPI Application",
    description = "Build FastAPI application and deploy using docker"
)

@app.get("/")
def home():
    return {"success": True, "message": "Welcome to Demo FastAPI Application 2.0!!"}

