from graph import Graph

graph = Graph()

# Adding nodes
graph.add_node("BedroomA")
graph.add_node("Kitchen")
graph.add_node("Living Room")
graph.add_node("Dining Room")
graph.add_node("charger dock")

# Adding directed edges
graph.add_edge("BedroomA", "Kitchen")
graph.add_edge("Kitchen", "Living Room")
graph.add_edge("Kitchen", "Dining Room")
graph.add_edge("Living Room", "Dining Room")
graph.add_edge("Living Room", "BedroomA")
graph.add_edge("Dining Room", "BedroomA")
graph.add_edge("Living Room", "charger dock")
graph.add_edge("charger dock", "Living Room")
graph.add_edge("Kitchen", "Living Room")
graph.add_edge("Kitchen", "Dining Room")
graph.add_edge("Living Room", "Dining Room")
graph.add_edge("Living Room", "BedroomA")
graph.add_edge("Dining Room", "BedroomA")

# Printing the adjacency list
print("Adjacency List:")
graph.print_adjacency_list()
print("================================")
# Performing full clean
print("\nDFS:")
graph.dfs("BedroomA")
print("\n")
print("================================")


print("\nBFS:")
graph.bfs("BedroomA")
print("\n")
print("================================")
