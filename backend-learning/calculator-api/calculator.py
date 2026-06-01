from fastapi import FastAPI, Depends
@app.get("/add")
def add(a: int, b: int):
    return {"result": a + b}