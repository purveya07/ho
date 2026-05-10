from concurrent.futures import ThreadPoolExecutor
from collections import defaultdict
import threading


class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.graph = defaultdict(list)

        self.visited = [False] * vertices
        self.lock = threading.Lock()

    def add_edge(self, u, v):

        self.graph[u].append(v)
        self.graph[v].append(u)

    def parallel_dfs(self, node):

        with self.lock:
            if self.visited[node]:
                return
            self.visited[node] = True

        print(node, end=" ")

        futures = []

        with ThreadPoolExecutor() as executor:

            for neighbor in self.graph[node]:

                with self.lock:
                    already_visited = self.visited[neighbor]

                if not already_visited:
                    futures.append(
                        executor.submit(self.parallel_dfs, neighbor)
                    )

            for future in futures:
                future.result()


if __name__ == "__main__":

    vertices = int(input("Enter number of vertices: "))
    edges = int(input("Enter number of edges: "))

    g = Graph(vertices)

    print("\nEnter edges (u v):")

    for _ in range(edges):
        u, v = map(int, input().split())
        g.add_edge(u, v)

    start_node = int(input("\nEnter starting node for DFS: "))

    print("\nParallel DFS Traversal:")
    g.parallel_dfs(start_node)

    print()