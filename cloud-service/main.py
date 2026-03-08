from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Cloud Service Running"}

@app.post("/final-process")
def final_process(task: dict):
    return {
        "status": "Processed at Cloud",
        "received_data": task
    }