#graph_visualiser.py
# === graph_visualizer.py ===
from graph import Graph
import tkinter as tk
import math
import tkinter.simpledialog
import time

class GraphVisualizer(tk.Tk):
    def __init__(self, graph):
        super().__init__()
        self.title("Graph Visualizer")
        self.graph = graph
        self.canvas = tk.Canvas(self, width=400, height=400, bg='white')
        self.canvas.pack()
        self.vertex_positions = {}
        self.draw_graph()

        # Add control buttons
        self.control_frame = tk.Frame(self)
        self.control_frame.pack()

        self.add_vertex_btn = tk.Button(self.control_frame, text="Add Vertex", command=self.add_vertex_prompt)
        self.add_vertex_btn.pack(side=tk.LEFT, padx=5)

        self.add_edge_btn = tk.Button(self.control_frame, text="Add Edge", command=self.add_edge_prompt)
        self.add_edge_btn.pack(side=tk.LEFT, padx=5)

        self.remove_vertex_btn = tk.Button(self.control_frame, text="Remove Vertex", command=self.remove_vertex_prompt)
        self.remove_vertex_btn.pack(side=tk.LEFT, padx=5)

        self.remove_edge_btn = tk.Button(self.control_frame, text="Remove Edge", command=self.remove_edge_prompt)
        self.remove_edge_btn.pack(side=tk.LEFT, padx=5)


        self.cycle_undirected_btn = tk.Button(
            self.control_frame, text="Detect Undirected Cycle", command=self.run_cycle_detection
        )
        self.cycle_undirected_btn.pack(side=tk.LEFT, padx=5)

        self.cycle_directed_btn = tk.Button(
            self.control_frame, text="Detect Directed Cycle", command=self.run_directed_cycle_detection
        )
        self.cycle_directed_btn.pack(side=tk.LEFT, padx=5)
        self.info_label = tk.Label(self, text="")
        self.info_label.pack(pady=5)

    def draw_graph(self):
        self.canvas.delete("all")
        radius = 20
        spacing = 100
        # Arrange vertices in a circle
        n = len(self.graph.graph)
        angle_gap = 360 / n if n else 0
        center_x, center_y = 200, 200
        for i, v in enumerate(self.graph.graph):
            angle = i * angle_gap
            x = center_x + spacing * math.cos(math.radians(angle))
            y = center_y + spacing * math.sin(math.radians(angle))
            self.vertex_positions[v] = (x, y)
            self.canvas.create_oval(x - radius, y - radius, x + radius, y + radius, fill='lightblue')
            self.canvas.create_text(x, y, text=v)

        # Draw edges
        for v in self.graph.graph:
            x1, y1 = self.vertex_positions[v]
            for nbr in self.graph.graph[v]:
                x2, y2 = self.vertex_positions[nbr]
                self.canvas.create_line(x1, y1, x2, y2, arrow=tk.LAST if self.graph.directed else None)
                if self.graph.weighted:
                    w = self.graph.weights.get((v, nbr), '')
                    mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
                    self.canvas.create_text(mid_x, mid_y, text=str(w), fill="red")
    
    def add_vertex_prompt(self):
        v = tk.simpledialog.askstring("Add Vertex", "Enter vertex name:")
        if v:
            self.graph.add_vertex(v)
            self.draw_graph()

    def add_edge_prompt(self):
        edge_info = tk.simpledialog.askstring("Add Edge", "Enter edge as 'V1,V2,weight'")
        if edge_info:
            parts = edge_info.split(',')
            v1, v2 = parts[0], parts[1]
            weight = int(parts[2]) if len(parts) == 3 else 0
            self.graph.add_edge(v1, v2, weight)
            self.draw_graph()

    def highlight_traversal(self, order):
        for v in order:
            x, y = self.vertex_positions[v]
            self.canvas.create_oval(x-20, y-20, x+20, y+20, fill='yellow')
            self.canvas.create_text(x, y, text=v)
            self.update()
            self.after(500)  

    def remove_vertex_prompt(self):
        v = tk.simpledialog.askstring("Remove Vertex", "Enter vertex name to remove:")
        if v:
            self.graph.remove_vertex(v)
            self.draw_graph()

    def remove_edge_prompt(self):
        edge_info = tk.simpledialog.askstring("Remove Edge", "Enter edge as 'V1,V2':")
        if edge_info:
            v1, v2 = edge_info.split(',')
            self.graph.remove_edge(v1, v2)
            self.draw_graph()

    def run_cycle_detection(self):
        if self.graph.directed:
            self.info_label.config(text="Undirected cycle detection works only on undirected graphs.")
            return

        visited = set()
        has_cycle = False

        def dfs(vertex, parent):
            nonlocal has_cycle
            visited.add(vertex)
            self.highlight_vertex(vertex, 'yellow')
            self.update()
            time.sleep(0.3)

            for nbr in self.graph.graph[vertex]:
                self.highlight_edge(vertex, nbr, 'orange')
                self.update()
                time.sleep(0.2)

                if nbr not in visited:
                    if dfs(nbr, vertex):
                        self.highlight_vertex(vertex, 'red')
                        self.highlight_vertex(nbr, 'red')
                        self.highlight_edge(vertex, nbr, 'red')
                        has_cycle = True
                        return True
                    
                elif nbr != parent:
                    self.highlight_vertex(vertex, 'red')
                    self.highlight_vertex(nbr, 'red')
                    self.highlight_edge(vertex, nbr, 'red')
                    has_cycle = True
                    return True
            return False

        for v in self.graph.graph:
            if v not in visited:
                if dfs(v, None):
                    break

        self.info_label.config(text="Cycle detected" if has_cycle else "No cycles found.")

    def run_directed_cycle_detection(self):
        if not self.graph.directed:
            self.info_label.config(text="Directed cycle detection works only on directed graphs.")
            return

        visited = set()
        rec_stack = set()
        has_cycle = False

        def dfs(vertex):
            nonlocal has_cycle
            visited.add(vertex)
            rec_stack.add(vertex)
            self.highlight_vertex(vertex, 'yellow')
            self.update()
            time.sleep(0.3)

            for nbr in self.graph.graph[vertex]:
                self.highlight_edge(vertex, nbr, 'orange')
                self.update()
                time.sleep(0.2)

                if nbr not in visited:
                    if dfs(nbr):
                        self.highlight_vertex(vertex, 'red')
                        self.highlight_vertex(nbr, 'red')
                        self.highlight_edge(vertex, nbr, 'red')
                        has_cycle = True
                        return True
                elif nbr in rec_stack:
                    self.highlight_vertex(vertex, 'red')
                    self.highlight_vertex(nbr, 'red')
                    self.highlight_edge(vertex, nbr, 'red')
                    has_cycle = True
                    return True

            rec_stack.remove(vertex)
            return False

        for v in self.graph.graph:
            if v not in visited:
                if dfs(v):
                    break

        self.info_label.config(text="Cycle detected!" if has_cycle else "No cycles found.")

    def highlight_vertex(self, vertex, color):
        x, y = self.vertex_positions[vertex]
        self.canvas.create_oval(x-20, y-20, x+20, y+20, fill=color)
        self.update()

    def highlight_edge(self, v1, v2, color):
        # simple version: redraw line in new color
        x1, y1 = self.vertex_positions[v1]
        x2, y2 = self.vertex_positions[v2]
        self.canvas.create_line(x1, y1, x2, y2, fill=color, width=3)
        self.update()



if __name__ == "__main__":
    # Undirected graph for testing undirected cycle
    g_undirected = Graph(directed=False)
    for v in ['A', 'B', 'C']:
        g_undirected.add_vertex(v)
    g_undirected.add_edge('A', 'B')
    g_undirected.add_edge('B', 'C')
    g_undirected.add_edge('C', 'A')  # cycle

    # Directed graph for testing directed cycle
    g_directed = Graph(directed=True)
    for v in ['A', 'B', 'C', 'D']:
        g_directed.add_vertex(v)
    g_directed.add_edge('A', 'B')
    g_directed.add_edge('B', 'C')
    g_directed.add_edge('C', 'A')  # cycle
    g_directed.add_edge('C', 'D')

    # Choose which graph to visualize
    app = GraphVisualizer(g_undirected)  # Test undirected cycle detection
    # app = GraphVisualizer(g_directed)  # Test directed cycle detection

    app.mainloop()