# CSCI 4041 · Robot Vacuum Traversal

I modeled a house as an unweighted, undirected graph. Each vertex is a room or the charger dock, and each edge is a doorway the vacuum can use in either direction. The vacuum has two jobs. While it has power, it uses depth-first search (DFS) to clean rooms and a greedy rule to pick which branch to explore first. When its battery reaches zero, it switches to breadth-first search (BFS) to locate the dock.

## Running the simulation

From the project directory, run `python3 main.py`. The program uses only the Python standard library and runs two examples without asking for input. Each example prints the house’s adjacency list first, so you can compare the rooms and doorways with the traversal that follows.

| Example in `main.py` | What to look for in the console |
| --- | --- |
| Original house | DFS cleans all four rooms and finishes with 33.32% battery. The driver then calls BFS separately from `BedroomA` to demonstrate the dock search. |
| Expanded house | The sixth cleaning step uses the last of the battery in the Laundry Room. DFS calls BFS from that room automatically. |

## Development blog

### Building the house and adding DFS

My intial commits were based around what I felt were going to be the most challenging parts. I first modeled a house as a graph with letterd vertices and a directed adjanecy list to get an idea of how I wanted to model the house itself and see if it works for this problem. I  was mostly happy with it so then I started replacing the letters with the actual names of rooms like BedRoomA and Kitchen. A simple python dict that contains the neighbour lists fit my problem well because then the vaccume can look up every room reachable through one doorway from its current room. 

From there, I wanted to start implementing the core dsa concepts from class into the project. I started with DFS for cleaning as I felt like it was suited for discovery of the rooms and general effcient, simple traversal by exploring as deeply as possible into each branch of the house before backtracking. On entering a room, the method adds the room to a visited set. It then picks an unvisited neighbor and passes that same set into the recursive call. When a branch runs out of rooms, the call returns and the previous room can try its remaining neighbors. Sharing the set matters in this house. For example, there is a loop from BedroomA through Kitchen and Living Room back to BedroomA. By the time DFS sees BedroomA again, it already has a record of cleaning it.

### Using BFS to find the dock

From here, I wanted to make the vaccum more sophisticated so I added a charging dock. With my earlier implementation I used dfs for general traversal and exploring the rooms so the vaccum can clean every room but now I needed a different algorithim to find the dock. when searching for the dock, it makes more sense to check rooms one doorway away rather than two doorooms away so I implemented BFS. Every doorway counts as one edge, so BFS first discovers the dock at the smallest possible number of doorways from the search’s starting room.

I implemented the BFS queue with a simple Python list. I append newly discovered rooms at the back, mark them visited immediately, and take the next room from the front with `pop(0)`. This keeps two rooms that share a neighbor from adding it to the queue twice. BFS gets its own visited record because a room that DFS already cleaned may be the only way to reach the dock.

The original house makes the output easier to interpret. Starting at BedroomA, BFS checks BedroomA, Kitchen, and Living Room. While examining Living Room’s neighbors, it discovers the dock and stops. The shortest route is BedroomA then Living Room then charger dock. Kitchen appears in the output because it was searched. The program stops at discovery. Driving back to the dock would require keeping track of which room led to each discovery.

### Choosing a branch with limited battery

I wanted to revisit a quality of the graph which I had made earlier but realized was inaccurate. In a house, you can go from one room to another and then come back to the same room you were orginally at. My previous graph had everyting going only one way. So I changed my add_edge method to record doorways in both directions and skip duplication connections. I also gave each house a fresh 100% charge and made cleaning a room cost 16.67 percentage points. In the expanded house, that budget covers six rooms, so the DFS order determines which rooms get cleaned.

Another major idea I implemented around this time was a greedy algorithim. The greedy rule decides which neighbor DFS tries first. At each room, I count how many unvisited, non-dock rooms each neighbor connects to. I sort the resulting `(count, room)` pairs in descending order, then recurse into eligible neighbors in that order. A larger count means the vacuum would have more unexplored doorways available after its next move. I also dealt with equal counts by reverse room-name order.

The first decision at BedroomA shows how the extra hallway changes the scores.

| Candidate | Score in original house | Score in expanded house |
| --- | ---: | ---: |
| Dining Room | 2 | 3 |
| Kitchen | 2 | 2 |
| Living Room | 2 | 2 |

In the original house, Living Room wins the three-way tie. Its doorway to the dock contributes nothing to its cleaning score. In the expanded house, Dining Room gains a doorway to the unvisited Hallway and wins outright. The resulting cleaning order is BedroomA to Dining Room to Hallway to Office to Guest Bedroom to Laundry Room. At 0.00%, the search for the dock begins in the Laundry Room.

Comparing the two runs clarified what the greedy choice accomplishes. Adding one doorway changes which rooms get cleaned before power runs out. The score only looks one move ahead, and the simulation charges the same amount for each cleaned room.
