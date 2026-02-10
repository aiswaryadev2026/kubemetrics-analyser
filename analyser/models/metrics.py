from pydantic import BaseModel
from typing import List

class NodeMetric(BaseModel):
    name: str
    cpu_usage: float
    memory_usage: float
    ready: bool

class PodMetric(BaseModel):
    name: str
    namespace: str
    node: str
    cpu_usage: float
    cpu_request: float
    memory_usage: float
    memory_limit: float
    restarts: int

class ClusterMetrics(BaseModel):
    nodes: List[NodeMetric]
    pods: List[PodMetric]
