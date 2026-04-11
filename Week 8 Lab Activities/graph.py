# graph.py

class Graph:
    def __init__(self, directed=False, weighted=False):
        self.graph = {}  # adjacency list
        self.weights = {}  # edge weights
        self.directed = directed
        self.weighted = weighted

    # Add a vertex
    def add_vertex(self, vertex):
        if vertex not in self.graph:
            self.graph[vertex] = []

    # Add an edge
    def add_edge(self, vertex1, vertex2, weight=0):
        if vertex1 in self.graph and vertex2 in self.graph:
            self.graph[vertex1].append(vertex2)
            if self.weighted:
                self.weights[(vertex1, vertex2)] = weight
            if not self.directed:
                self.graph[vertex2].append(vertex1)
                if self.weighted:
                    self.weights[(vertex2, vertex1)] = weight
        else:
            print("One or both vertices not found in graph.")

    # Remove an edge
    def remove_edge(self, vertex1, vertex2):
        if vertex1 in self.graph and vertex2 in self.graph and vertex2 in self.graph[vertex1]:
            self.graph[vertex1].remove(vertex2)
            if self.weighted:
                self.weights.pop((vertex1, vertex2), None)
            if not self.directed and vertex1 in self.graph[vertex2]:
                self.graph[vertex2].remove(vertex1)
                if self.weighted:
                    self.weights.pop((vertex2, vertex1), None)
        else:
            print("Edge not present in graph.")

    # Remove a vertex
    def remove_vertex(self, vertex):
        if vertex in self.graph:
            # Remove all edges pointing to this vertex
            for v in list(self.graph.keys()):
                if vertex in self.graph[v]:
                    self.remove_edge(v, vertex)
            # Remove outgoing edges and weights
            if self.weighted:
                for neighbor in self.graph[vertex]:
                    self.weights.pop((vertex, neighbor), None)
            del self.graph[vertex]
        else:
            print("Vertex not present in graph.")

    # Print graph
    def print_graph(self):
        for vertex, neighbors in self.graph.items():
            if not neighbors:
                print(vertex)
            else:
                if self.weighted:
                    edges_with_weights = [(n, self.weights.get((vertex, n), 0)) for n in neighbors]
                    if self.directed:
                        print(f"{vertex} --> {edges_with_weights}")
                    else:
                        print(f"{vertex} --- {edges_with_weights}")
                else:
                    if self.directed:
                        print(f"{vertex} --> {' '.join(neighbors)}")
                    else:
                        print(f"{vertex} --- {' '.join(neighbors)}")

    # Breadth First Search
    def bfs(self, start_vertex):
        visited = {start_vertex}
        queue = [start_vertex]

        while queue:
            vertex = queue.pop(0)
            print(vertex, end=' ')
            for neighbor in self.graph[vertex]:
                if neighbor not in visited:
                    queue.append(neighbor)
                    visited.add(neighbor)
        print()
        return visited

    # Depth First Search
    def dfs(self, start_vertex):
        visited = set()
        stack = [start_vertex]

        while stack:
            vertex = stack.pop()
            if vertex not in visited:
                visited.add(vertex)
                print(vertex, end=' ')
            for neighbor in self.graph[vertex]:
                if neighbor not in visited:
                    stack.append(neighbor)
        print()
        return visited

    # Cycle detection helpers
    def cycle_dfs(self, current_vertex, visited: set, parent_vertex):
        visited.add(current_vertex)

        for neighbor in self.graph[current_vertex]:
            if neighbor not in visited:
                if self.cycle_dfs(neighbor, visited, current_vertex):
                    return True
            elif parent_vertex != neighbor:
                return True

        return False

    def has_undirected_cycle(self):
        visited = set()

        for vertex in self.graph:
            if vertex not in visited:
                if self.cycle_dfs(vertex, visited, None):
                    return True

        return False
    
    def bfs(self, start_vertex, print_output=True):
        visited = {start_vertex}
        queue = [start_vertex]

        while queue:
            vertex = queue.pop(0)
            if print_output:
                print(vertex, end=' ')
            for neighbor in self.graph[vertex]:
                if neighbor not in visited:
                    queue.append(neighbor)
                    visited.add(neighbor)
        if print_output:
            print()
        return visited

    def dfs(self, start_vertex, print_output=True):
        visited = set()
        stack = [start_vertex]

        while stack:
            vertex = stack.pop()
            if vertex not in visited:
                visited.add(vertex)
                if print_output:
                    print(vertex, end=' ')
            for neighbor in self.graph[vertex]:
                if neighbor not in visited:
                    stack.append(neighbor)
        if print_output:
            print()
        return visited