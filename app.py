from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "status": "Success",
        "message": "Docker + FastAPI Project Running"
    }

@app.get("/health")
def health():
    return {
        "status": "Healthy"
    }
