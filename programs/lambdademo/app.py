from typing import Literal

from fastapi import FastAPI, HTTPException
from mangum import Mangum
from pydantic import BaseModel, Field

app = FastAPI()


class CalculationRequest(BaseModel):
    operation: Literal['add', 'subtract', 'multiply', 'divide']
    num1: float = Field(allow_inf_nan=False)
    num2: float = Field(allow_inf_nan=False)


@app.post('/calculate')
def calculate(request: CalculationRequest) -> dict[str, float]:
    if request.operation == 'add':
        result = request.num1 + request.num2
    elif request.operation == 'subtract':
        result = request.num1 - request.num2
    elif request.operation == 'multiply':
        result = request.num1 * request.num2
    else:
        if request.num2 == 0:
            raise HTTPException(status_code=400, detail='Cannot divide by zero.')
        result = request.num1 / request.num2

    return {'result': result}


handler = Mangum(app)
