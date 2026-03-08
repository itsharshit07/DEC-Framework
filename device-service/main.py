from fastapi import FastAPI
import requests
import random

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Device Service Running"}


@app.get("/send-task")
def send_task():

    # Random Task Generation
    task_data = {
        "data_size": random.randint(50, 1000),       # KB
        "cpu_cycles": random.randint(5, 50),     # cycles per bit
        "deadline": round(random.uniform(1.0, 10.0), 2)
    }

    print("Generated Task:", task_data)

    response = requests.post(
        "http://decision-engine:8003/decide",
        json=task_data
    )

    return response.json()