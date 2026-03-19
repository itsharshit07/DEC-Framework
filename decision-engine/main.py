from fastapi import FastAPI
import requests
import random

app = FastAPI()

F_DEVICE = 5e6
F_EDGE = 3e7
F_CLOUD = 3e7  

R_DEVICE_EDGE = 5e6
R_EDGE_CLOUD = 1e7

E_DEVICE = 3.0
E_EDGE = 1.5
E_CLOUD = 0.8

ALPHA = 0.7   # latency weight
BETA = 0.3    # energy weight

def simulate_load():
    return random.uniform(0.1, 0.7)

@app.post("/decide")
def decide(task: dict):

    D = task["data_size"] * 8 * 1024  # KB → bits
    C = task["cpu_cycles"]
    deadline = task.get("deadline", 5.0)

    # Simulate dynamic loads
    rho_device = simulate_load()
    rho_edge = simulate_load()
    rho_cloud = simulate_load()

    # -------- Device --------
    T_device = (D * C) / (F_DEVICE * (1 - rho_device))
    E_device = E_DEVICE * ((D * C) / F_DEVICE)

    # -------- Edge --------
    T_edge = (
        (D / R_DEVICE_EDGE) +
        ((D * C) / (F_EDGE * (1 - rho_edge)))
    )
    E_edge = E_EDGE * ((D * C) / F_EDGE)

    # -------- Cloud --------
    T_cloud = (
        (D / R_DEVICE_EDGE) +
        (D / R_EDGE_CLOUD) +
        ((D * C) / (F_CLOUD * (1 - rho_cloud)))
    )
    E_cloud = E_CLOUD * ((D * C) / F_CLOUD)

    # Store results
    results = {
        "device": {"T": T_device, "E": E_device},
        "edge": {"T": T_edge, "E": E_edge},
        "cloud": {"T": T_cloud, "E": E_cloud}
    }

    print("📊 Metrics:", results)

    valid_nodes = {
        k: v for k, v in results.items()
        if v["T"] <= deadline
    }

    fallback_used = False

    # If no node meets deadline → fallback
    if not valid_nodes:
        print("⚠️ No node meets deadline → using fallback")
        valid_nodes = results
        fallback_used = True

    scores = {
        k: ALPHA * v["T"] + BETA * v["E"]
        for k, v in valid_nodes.items()
    }

    print("📈 Scores:", scores)

    best_node = min(scores, key=scores.get)

    print("✅ Selected Node:", best_node)

    if best_node == "device":
        return {
            "decision": "device",
            "metrics": results,
            "fallback_used": fallback_used
        }

    elif best_node == "edge":
        response = requests.post(
            "http://edge-service:8001/process-task",
            json=task
        )
        return {
            "decision": "edge",
            "metrics": results,
            "fallback_used": fallback_used,
            "result": response.json()
        }

    else:
        response = requests.post(
            "http://cloud-service:8002/final-process",
            json=task
        )
        return {
            "decision": "cloud",
            "metrics": results,
            "fallback_used": fallback_used,
            "result": response.json()
        }