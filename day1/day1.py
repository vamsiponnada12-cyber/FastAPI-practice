# synchronous Execution and Asynchronous Execution
#sync --->>function  waits for an operation to finish
#Async--->>can suspend while waiting for an awaitable operation
"""import time

from fastapi import FastAPI
def task(name):
    time.sleep(2)
    print(f"Task completed: {name}")
task("order for ranjith")
task("order for ramesh")
task("order for rakesh")
#CONCURRENT EXECUTION
import asyncio
async def task(name):
    await asyncio.sleep(2)
    print(f"Task completed: {name}")
async def main():
    await asyncio.gather(
        task("order for ranjith"),
        task("order for sampath"),
        task("order for vamsi")
    )
asyncio.run(main())
#use async def with non blocking ,awaiting libraries--->>FastAPI
#FastAPI runs ordinary route functions in a threadpool, so they are not blocking the event loop.
#pydantic --->> python data validation library, used by fastapi to validate request and response data
"""

from fastapi import FastAPI
import uvicorn
#create an object
app = FastAPI(title="welcome")
@app.get("/")
def home():
    return {"message": "Welcome to FastAPI",
            "Batch": "PFS-006",
            "names": ["ranjith", "sampath", "vamsi"],
            "City": "Hyderabad",
            "State": "Telangana",}
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)