from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/greet")
async def greet():
    return {"message": "Hello World"}

def calculate(n: int) -> int:
    if n <= 2:
        return 1
    return calculate(n - 1) + calculate(n - 2)

@app.get("/fibonacci/{n}")
async def fibonacci(n: int):
    if n < 1:
        return HTTPException(status_code=400, detail="n must be a positive integer")
    return {"fibonacci": calculate(n)}
