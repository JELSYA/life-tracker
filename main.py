from fastapi import FastAPI

app = FastAPI(title = "Life Tracker API")

@app.get("/")
def root():
    return {"status": "ok", "message": "Life Tracker API работает!"}

@app.get("/health")
def health_check():
    return {"service": "life-tracker", "healthy": True}