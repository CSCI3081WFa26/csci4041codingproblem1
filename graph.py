class Graph:
    def __init__(self):
        # Initialize an empty dictionary to store the graph's adjacency list
        self.graph = {}
        self.visited = set()  # To keep track of cleaned rooms
        self.charge = 100.0
    
    def add_node(self, node):
        # Add a new node to the graph with an empty list of neighbors
        self.graph[node] = []
    
    def add_edge(self, start, end):
        # Ensure nodes exist, then add a connection in both directions.
        if start not in self.graph:
            self.add_node(start)
        if end not in self.graph:
            self.add_node(end)
        if end not in self.graph[start]:
            self.graph[start].append(end)
        if start != end and start not in self.graph[end]:
            self.graph[end].append(start)

    def print_adjacency_list(self):
        
        for node, neighbors in self.graph.items():
            print(f'{node} -> {neighbors}')
    
    def dfs(self, start, visited=None):
        # Perform Depth-First Search starting from the given node
        if visited is None:
            visited = set()
        visited.add(start)
        print(f"Cleaning in {start}...")

        if start != "charger dock":
            self.charge = max(0, self.charge - 16.67)
            print(f"Battery remaining: {self.charge:.2f}%")
            if self.charge <= 0:
                print("Battery depleted! Searching for the charger dock...")
                self.bfs(start)
                return

        # Count how many unvisited rooms each neighbor connects to
        ranked = []
        for neighbor in self.graph[start]:
            unvisited_count = 0
            for room in self.graph[neighbor]:
                if room not in visited and room != "charger dock":
                    unvisited_count += 1
            ranked.append((unvisited_count, neighbor))

        # Highest count first
        ranked.sort(reverse=True)

        for count, neighbor in ranked:
            if neighbor not in visited and neighbor != "charger dock" and self.charge > 0:
                self.dfs(neighbor, visited)
                if self.charge <= 0:
                    return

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
                    


