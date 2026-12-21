from fastapi import FastAPI

app = FastAPI(title="URL Shortener API")

@app.get("/health")
def health():
    return{"status":"ok"}
