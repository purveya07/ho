from concurrent.futures import ThreadPoolExecutor
from collections import defaultdict
import threading

class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.graph = defaultdict(list)

    def add_edge(self, u, v):
        # Undirected Graph
        self.graph[u].append(v)
        self.graph[v].append(u)

    def parallel_bfs(self, start):

        visited = [False] * self.V
        visited[start] = True

        frontier = [start]

        lock = threading.Lock()

        print("\nParallel BFS Traversal:", end=" ")

        while frontier:

            next_frontier = []

            def process_node(node):

                local_nodes = []

                print(node, end=" ")

                for neighbor in self.graph[node]:

                    with lock:
                        if not visited[neighbor]:
                            visited[neighbor] = True
                            local_nodes.append(neighbor)

                return local_nodes

            with ThreadPoolExecutor() as executor:

                results = executor.map(process_node, frontier)

                for nodes in results:
                    next_frontier.extend(nodes)

            frontier = next_frontier

        print()

if __name__ == "__main__":

    vertices = int(input("Enter number of vertices: "))

    edges = int(input("Enter number of edges: "))

    g = Graph(vertices)

    print("\nEnter edges (u v):")

    for _ in range(edges):
        u, v = map(int, input().split())
        g.add_edge(u, v)

    start_node = int(input("\nEnter starting vertex for BFS: "))

    g.parallel_bfs(start_node)