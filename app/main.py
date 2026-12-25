from fastapi import FastAPI


dockerApp=FastAPI(
    title="Demo FastAPI Application",
    description="Build FastAPI application and deploy using docker"
)

@dockerApp.get("/")
async def home():
    return {"success": True, "message": "Welcome to Demo FastAPI Application 2.0!!"}
