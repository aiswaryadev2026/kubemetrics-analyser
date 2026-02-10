from analyser.fetcher.node_metrics import fetch_node_metrics

nodes = fetch_node_metrics()

for n in nodes:
    print(n)
