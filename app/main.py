from fastapi import FastAPI
from app.services.parser import parse_text

app = FastAPI(title="CVSort")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/parse-test")
def parse_test():
    with open("data/raw_cvs/sample.txt", "r" , encoding="utf-8") as f:
        text = f.read()

    candidate = parse_text(text)
    return candidate.model_dump()