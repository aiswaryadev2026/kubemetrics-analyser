def detect_node_pressure(nodes):
    alerts = []

    for node in nodes:
        if node.cpu_usage > 80 or node.memory_usage > 80:
            alerts.append({
                "node": node.name,
                "issue": "ResourcePressure",
                "cpu": node.cpu_usage,
                "memory": node.memory_usage
            })

    return alerts
