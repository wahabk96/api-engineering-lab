from fastapi import FastAPI, Depends
@app.get("/echo")
def echo(text: str):
    return {"you_sent": text}