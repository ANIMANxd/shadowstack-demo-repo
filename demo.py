from dataclasses import dataclass
from typing import Generator, TypeVar, Generic
from abc import ABC, abstractmethod
import functools
from collections import defaultdict

T = TypeVar('T')

@dataclass
class Node(Generic[T]):
    value: T
    children: list['Node[T]'] = None
    
    def __post_init__(self):
        if self.children is None:
            self.children = []

class TreeProcessor(ABC):
    @abstractmethod
    def process(self, node: Node) -> any:
        pass

class DepthFirstProcessor(TreeProcessor):
    def process(self, node: Node) -> Generator:
        yield node.value
        for child in node.children:
            yield from DepthFirstProcessor().process(child)

@functools.lru_cache(maxsize=128)
def fibonacci(n: int) -> int:
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

class GraphAnalyzer:
    def __init__(self):
        self.graph = defaultdict(list)
    
    def add_edge(self, u: int, v: int) -> None:
        self.graph[u].append(v)
    
    def dfs(self, start: int, visited: set = None) -> list:
        if visited is None:
            visited = set()
        visited.add(start)
        result = [start]
        for neighbor in self.graph[start]:
            if neighbor not in visited:
                result.extend(self.dfs(neighbor, visited))
        return result

if __name__ == "__main__":
    root = Node(1, [Node(2), Node(3, [Node(4)])])
    processor = DepthFirstProcessor()
    print("Tree traversal:", list(processor.process(root)))
    print("Fibonacci(10):", fibonacci(10))