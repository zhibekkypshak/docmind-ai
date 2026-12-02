from fastapi import FastAPI

from documents import router as documents_router


app = FastAPI(title="DocMind AI")
app.include_router(documents_router)


@app.get("/")
def home():
    return {"message": "Welcome to DocMind AI!"}