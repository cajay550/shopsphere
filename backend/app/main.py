from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "application":"ShopSphere",
        "status":"running"
    }

@app.get("/health")
def health():
    return {
        "health":"ok"
    }
