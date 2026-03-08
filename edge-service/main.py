from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Edge Service Running"}

@app.post("/process-task")
def process_task(task: dict):
    return {
        "status": "Processed at Edge",
        "data": task
    }