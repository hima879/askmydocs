from fastapi import FastAPI

app = FastAPI(title="askmydocs")

@app.get("/health")
def health():
    return {"status": "ok"}