@app.get("/")
def home():
    return {"message": "hello"}