from collections import defaultdict

def correlate(metrics):
    node_map = defaultdict(list)

    for pod in metrics.pods:
        node_map[pod.node].append(pod)

    return node_map
