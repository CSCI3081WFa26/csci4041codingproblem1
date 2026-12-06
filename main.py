from graph import Graph

print("\n============EXAMPLE1===================")
print("Example 1: Original house graph")
original_graph = Graph()

# Add the original rooms and charger dock.
for node in ("BedroomA", "Kitchen", "Living Room", "Dining Room", "charger dock"):
	original_graph.add_node(node)

# Add the original undirected connections.
original_graph.add_edge("BedroomA", "Kitchen")
original_graph.add_edge("Kitchen", "Living Room")
original_graph.add_edge("Kitchen", "Dining Room")
original_graph.add_edge("Living Room", "Dining Room")
original_graph.add_edge("Living Room", "BedroomA")
original_graph.add_edge("Dining Room", "BedroomA")
original_graph.add_edge("Living Room", "charger dock")

print("Adjacency List:")
original_graph.print_adjacency_list()
print("\n")
print("DFS:")
original_graph.dfs("BedroomA")
print("BFS:")
print("\n")
original_graph.bfs("BedroomA")


print("\n============EXAMPLE2===================")
print("\nExample 2: Expanded house graph (battery depletion)")
battery_test_graph = Graph()

# Add additional rooms so the robot cannot finish before its battery runs out.
for node in (
	"BedroomA",
	"Kitchen",
	"Living Room",
	"Dining Room",
	"charger dock",
	"Hallway",
	"Bathroom",
	"Office",
	"Guest Bedroom",
	"Laundry Room",
	"Garage",
	"Nursery",
	"Sunroom",
	"Basement",
):
	battery_test_graph.add_node(node)

# Add undirected connections for the expanded house.
battery_test_graph.add_edge("BedroomA", "Kitchen")
battery_test_graph.add_edge("Kitchen", "Living Room")
battery_test_graph.add_edge("Kitchen", "Dining Room")
battery_test_graph.add_edge("Living Room", "Dining Room")
battery_test_graph.add_edge("Living Room", "BedroomA")
battery_test_graph.add_edge("Dining Room", "BedroomA")
battery_test_graph.add_edge("Living Room", "charger dock")
battery_test_graph.add_edge("Dining Room", "Hallway")
battery_test_graph.add_edge("Hallway", "Bathroom")
battery_test_graph.add_edge("Hallway", "Office")
battery_test_graph.add_edge("Office", "Guest Bedroom")
battery_test_graph.add_edge("Guest Bedroom", "Laundry Room")
battery_test_graph.add_edge("Laundry Room", "Garage")
battery_test_graph.add_edge("Bathroom", "Nursery")
battery_test_graph.add_edge("Nursery", "Sunroom")
battery_test_graph.add_edge("Sunroom", "Basement")
battery_test_graph.add_edge("Basement", "Hallway")

print("Adjacency List:")
battery_test_graph.print_adjacency_list()
print("\n")
print("DFS:")
battery_test_graph.dfs("BedroomA")