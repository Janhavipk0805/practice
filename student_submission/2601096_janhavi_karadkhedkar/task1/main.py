
# Import FastAPI
from fastapi import FastAPI

# Create FastAPI application
app = FastAPI()

# Home route
@app.get("/")
def greet():
    return {
        "result": "Fine"
    }

# Addition route
@app.get("/add")
def add_numbers(a: int, b: int):
    result = a + b
    return {
        "operation": "Addition",
        "number1": a,
        "number2": b,
        "result": result
    }

# Subtraction route
@app.get("/subtract")
def subtract_numbers(a: int, b: int):
    result = a - b
    return {
        "operation": "Subtraction",
        "number1": a,
        "number2": b,
        "result": result
    }
