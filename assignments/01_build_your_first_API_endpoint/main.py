from fastapi import FastAPI

app = FastAPI(title="FlyRank BE-01")


@app.get("/")
def health():
    return {"status": "ok", "service": "flyrank-be-01"}


@app.get("/hello/{name}")
def hello(name: str):
    return {"message": f"Hello, {name}!"}
