class Graph:
    def __init__(self):
        # Initialize an empty dictionary to store the graph's adjacency list
        self.graph = {}
        self.visited = set()  # To keep track of cleaned rooms
    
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
        print(f"Cleaning in {start}...")
        for neighbor in self.graph[start]:
            if neighbor not in visited and neighbor != "charger dock":
                self.dfs(neighbor, visited)

    def bfs(self, start, visited=None):

        # Mark all the vertices as not visited
        if visited is None:
            visited = {node: False for node in self.graph}

        # Create a queue for BFS
        queue = []

        # Mark the source node as
        # visited and enqueue it
        queue.append(start)
        visited[start] = True

        while queue:

            # Dequeue a vertex from
            # queue and print it
            s = queue.pop(0)
            print(f"Searching for charger dock in {s}...")

            # Get all adjacent vertices of the
            # dequeued vertex s.
            # If an adjacent has not been visited,
            # then mark it visited and enqueue it
            for i in self.graph[s]:
                if not visited[i]:
                    queue.append(i)
                    visited[i] = True
                    if visited[i] == True and i == "charger dock":
                        print(f"Charger dock found!")
                        return
                    


