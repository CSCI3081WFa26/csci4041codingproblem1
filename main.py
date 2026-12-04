from graph import Graph

graph = Graph()

# Adding nodes
graph.add_node("BedroomA")
graph.add_node("Kitchen")
graph.add_node("Living Room")
graph.add_node("Dining Room")

# Adding directed edges
graph.add_edge("BedroomA", "Kitchen")
graph.add_edge("Kitchen", "Living Room")
graph.add_edge("Kitchen", "Dining Room")
graph.add_edge("Living Room", "Dining Room")
graph.add_edge("Living Room", "BedroomA")
graph.add_edge("Dining Room", "BedroomA")
graph.add_edge("Kitchen", "Living Room")
graph.add_edge("Kitchen", "Dining Room")
graph.add_edge("Living Room", "Dining Room")
graph.add_edge("Living Room", "BedroomA")
graph.add_edge("Dining Room", "BedroomA")

# Printing the adjacency list
print("Adjacency List:")
graph.print_adjacency_list()

# Performing DFS starting from node "BedroomA"
print("\nDFS:")
graph.dfs("BedroomA")
print("\n")