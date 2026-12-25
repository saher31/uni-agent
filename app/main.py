from fastapi import FastAPI
from app.api.chat import router

app = FastAPI(title="uni-agent")
app.include_router(router)


