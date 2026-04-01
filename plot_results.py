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

# 🔥 NEW: for strategy comparison
decision_latency = []

for i, entry in enumerate(data):

    decision = entry.get("decision", "none")
    metrics = entry.get("metrics", {})
    fallback = entry.get("fallback_used", False)

    # Count decisions
    if "device" in decision:
        device_count += 1
        decision_latency.append(metrics.get("device", {}).get("T", 0))

    elif "edge" in decision:
        edge_count += 1
        decision_latency.append(metrics.get("edge", {}).get("T", 0))

    elif "cloud" in decision:
        cloud_count += 1
        decision_latency.append(metrics.get("cloud", {}).get("T", 0))

    # Count fallback
    if fallback:
        fallback_yes += 1
    else:
        fallback_no += 1

    # Store latencies
    task_ids.append(i + 1)

    device_latency.append(metrics.get("device", {}).get("T", 0))
    edge_latency.append(metrics.get("edge", {}).get("T", 0))
    cloud_latency.append(metrics.get("cloud", {}).get("T", 0))


# ================================
# 📊 1. Task Distribution
# ================================
plt.figure()
plt.bar(["Device", "Edge", "Cloud"], [device_count, edge_count, cloud_count])
plt.title("Task Offloading Distribution")
plt.xlabel("Execution Node")
plt.ylabel("Number of Tasks")
plt.savefig("distribution.png")
plt.show()


# ================================
# 📊 2. Latency per Task
# ================================
plt.figure()
plt.plot(task_ids, device_latency, marker='o', label="Device")
plt.plot(task_ids, edge_latency, marker='s', label="Edge")
plt.plot(task_ids, cloud_latency, marker='^', label="Cloud")

plt.title("Latency Comparison per Task")
plt.xlabel("Task ID")
plt.ylabel("Latency (seconds)")
plt.legend()
plt.grid()
plt.savefig("latency.png")
plt.show()


# ================================
# 📊 3. Fallback Usage
# ================================
plt.figure()
plt.bar(["Fallback Used", "Normal"], [fallback_yes, fallback_no])
plt.title("Fallback Mechanism Usage")
plt.xlabel("Execution Type")
plt.ylabel("Number of Tasks")
plt.savefig("fallback.png")
plt.show()


# ================================
# 🔥 4. Strategy Comparison (NEW)
# ================================

# Average latencies
avg_device = sum(device_latency) / len(device_latency)
avg_edge = sum(edge_latency) / len(edge_latency)
avg_cloud = sum(cloud_latency) / len(cloud_latency)
avg_decision = sum(decision_latency) / len(decision_latency)

plt.figure()
plt.bar(
    ["Static Device", "Static Edge", "Static Cloud", "Proposed"],
    [avg_device, avg_edge, avg_cloud, avg_decision]
)

plt.title("Strategy Comparison (Average Latency)")
plt.xlabel("Strategy")
plt.ylabel("Average Latency (seconds)")
plt.savefig("comparison.png")
plt.show()