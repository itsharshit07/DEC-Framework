import json
import matplotlib.pyplot as plt

with open("results.json", "r", encoding="utf-8-sig") as f:
    data = json.load(f)

device_count = 0
edge_count = 0
cloud_count = 0

fallback_yes = 0
fallback_no = 0

task_ids = []
device_latency = []
edge_latency = []
cloud_latency = []

for entry in data:

    decision = entry.get("decision", "none")
    metrics = entry.get("metrics", {})
    fallback = entry.get("fallback_used", False)

    # Count decisions
    if decision == "device":
        device_count += 1
    elif decision == "edge":
        edge_count += 1
    elif decision == "cloud":
        cloud_count += 1

    # Count fallback
    if fallback:
        fallback_yes += 1
    else:
        fallback_no += 1

    # Store latencies safely
    task_ids.append(entry.get("task_id", 0))

    device_latency.append(metrics.get("device", {}).get("T", 0))
    edge_latency.append(metrics.get("edge", {}).get("T", 0))
    cloud_latency.append(metrics.get("cloud", {}).get("T", 0))


plt.figure()
plt.bar(["Device", "Edge", "Cloud"], [device_count, edge_count, cloud_count])
plt.title("Task Offloading Distribution")
plt.xlabel("Execution Node")
plt.ylabel("Number of Tasks")
plt.show()

plt.figure()
plt.plot(task_ids, device_latency, marker='o', label="Device")
plt.plot(task_ids, edge_latency, marker='s', label="Edge")
plt.plot(task_ids, cloud_latency, marker='^', label="Cloud")

plt.title("Latency Comparison per Task")
plt.xlabel("Task ID")
plt.ylabel("Latency (seconds)")
plt.legend()
plt.grid()
plt.show()

plt.figure()
plt.bar(["Fallback Used", "Normal"], [fallback_yes, fallback_no])
plt.title("Fallback Mechanism Usage")
plt.xlabel("Decision Type")
plt.ylabel("Number of Tasks")
plt.show()