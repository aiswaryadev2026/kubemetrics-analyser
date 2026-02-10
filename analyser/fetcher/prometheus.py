import requests

PROM_URL = "http://localhost:9090/api/v1/query"

def query(promql: str):
    resp = requests.get(
        PROM_URL,
        params={"query": promql},
        timeout=5
    )
    resp.raise_for_status()
    return resp.json()["data"]["result"]
