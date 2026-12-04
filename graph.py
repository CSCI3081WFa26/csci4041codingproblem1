class Graph:
    def __init__(self):
        # Initialize an empty dictionary to store the graph's adjacency list
        self.graph = {}
    
    def add_node(self, node):
        # Add a new node to the graph with an empty list of neighbors
        self.graph[node] = []
    
    def add_edge(self, start, end):
        # Ensure nodes exist and then add a directed edge from start to end
        if start not in self.graph:
            self.add_node(start)
        if end not in self.graph:
            self.add_node(end)
        # Append end to the list of neighbors for the start node
        self.graph[start].append(end)

    def print_adjacency_list(self):
        
        for node, neighbors in self.graph.items():
            print(f'{node} -> {neighbors}')
    
    def dfs(self, start, visited=None):
        # Perform Depth-First Search starting from the given node
        if visited is None:
            visited = set()
        visited.add(start)
        print(start, end=" ")
        for neighbor in self.graph[start]:
            if neighbor not in visited:
                self.dfs(neighbor, visited)


