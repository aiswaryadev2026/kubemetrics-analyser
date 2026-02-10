from analyser.fetcher.prometheus import query
from analyser.models.metrics import NodeMetric

def normalize_node(label_value: str) -> str:
    # KIND often reports instance as <node-name>:port
    return label_value.split(":")[0]

def fetch_node_metrics():
    cpu = query("""
        100 * (1 - avg by (node)(
          rate(node_cpu_seconds_total{mode="idle"}[5m])
        ))
    """)

    mem = query("""
        100 * (
          1 - (
            node_memory_MemAvailable_bytes
            /
            node_memory_MemTotal_bytes
          )
        )
    """)

    ready = query("""
        kube_node_status_condition{condition="Ready",status="true"}
    """)

    nodes = {}

    for item in cpu:
        node = normalize_node(item["metric"]["node"])
        nodes[node] = NodeMetric(
            name=node,
            cpu_usage=float(item["value"][1]),
            memory_usage=0.0,
            ready=False
        )

    for item in mem:
        node = normalize_node(item["metric"].get("node") or item["metric"].get("instance"))
        if node in nodes:
            nodes[node].memory_usage = float(item["value"][1])

    for item in ready:
        node = item["metric"]["node"]
        if node in nodes:
            nodes[node].ready = True

    return list(nodes.values())
