# @app.get("/hi")
# def greet(who):
#     return f"Hello {who}!!!"


# @app.post("/hi")
# def greet(who:str = Body(embed=True)):
#     return f"Hello? {who}?"

from fastapi import FastAPI
import asyncio

app = FastAPI()

@app.get("/hi")
async def greet():
    await asyncio.sleep(1)
    return "Hello? World?"


if __name__ == '__main__':
    from uvicorn import run
    run('hello:app', reload=True)

# or uvicorn <file>:name_of_fast_api_instance --reload