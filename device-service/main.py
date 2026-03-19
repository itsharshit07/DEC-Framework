from fastapi import FastAPI
import requests
import random

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Device Service Running"}

@app.get("/send-task")
def send_task():

    task_data = {
        "data_size": random.randint(50, 1000),       # KB
        "cpu_cycles": random.randint(5, 50),
        "deadline": round(random.uniform(5.0, 15.0), 2)
    }

    print("Generated Task:", task_data)

    response = requests.post(
        "http://decision-engine:8003/decide",
        json=task_data
    )

    return {
        "task": task_data,
        "response": response.json()
    }

from fastapi import Query

@app.get("/run-batch")
def run_batch(n: int = Query(10)):

    results = []

    for i in range(n):

        data_size = random.randint(50, 1000)
        cpu_cycles = random.randint(5, 50)

        D = data_size * 8 * 1024
        base = (D * cpu_cycles) / 1e7

        deadline = round(random.uniform(2.0 * base, 3.0 * base), 2)

        task_data = {
            "task_id": i + 1,
            "data_size": data_size,
            "cpu_cycles": cpu_cycles,
            "deadline": deadline
        }

        response = requests.post(
            "http://decision-engine:8003/decide",
            json=task_data
        ).json()

        results.append({
            "task_id": i + 1,
            "data_size": data_size,
            "cpu_cycles": cpu_cycles,
            "deadline": deadline,
            "decision": response.get("decision", "none"),
            "fallback_used": response.get("fallback_used", False),
            "metrics": response.get("metrics", {})
        })

    return results