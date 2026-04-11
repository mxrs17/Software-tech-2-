#graph_benchmarking.py
#===graph_benchmarking.py===
from graph import Graph
import time

def benchmark_graph_operations(num_vertices, num_edges):
    g = Graph()
    start_time = time.time()
    for i in range(num_vertices):
        g.add_vertex(str(i))
    vertex_time = time.time()
    print(f"Added {num_vertices} vertices in {vertex_time - start_time:.4f} seconds")

    import random
    edges_added = 0
    for _ in range(num_edges):
        v1 = str(random.randint(0, num_vertices -1))
        v2 = str(random.randint(0, num_vertices -1))
        if v1 != v2:
            g.add_edge(v1, v2)
            edges_added += 1
    edge_time = time.time()
    print(f"Added {edges_added} edges in {edge_time - vertex_time:.4f} seconds")

    # BFS timing (no print)
    if '0' in g.graph:
        bfs_start = time.time()
        g.bfs('0', print_output=False)
        bfs_time = time.time()
        print(f"BFS completed in {bfs_time - bfs_start:.4f} seconds")
    else:
        print("Vertex '0' not found for BFS")

    # DFS timing (no print)
    if '0' in g.graph:
        dfs_start = time.time()
        g.dfs('0', print_output=False)
        dfs_time = time.time()
        print(f"DFS completed in {dfs_time - dfs_start:.4f} seconds")

if __name__ == "__main__":
    for size in [10, 100, 1000]:
        print(f"\nBenchmarking graph with {size} vertices and {size*3} edges:")
        benchmark_graph_operations(num_vertices=size, num_edges=size*3)