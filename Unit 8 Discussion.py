
"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    # Return an empty list if the starting node does not exist.
    if start not in graph:
        return []

    visited = {start}
    traversal = []

    # A queue uses FIFO, allowing closer nodes to be visited first.
    queue = deque([start])

    while queue:
        current = queue.popleft()
        traversal.append(current)

        # Add unvisited neighbors so they can be explored next.
        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    # BFS explores each level first, while DFS follows
    # one path as far as possible before backtracking.
    return traversal


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    # Each node represents a section of a maintenance operation.
    # The edges represent connections between those sections.
    # Connections work in both directions.
    graph = {
        "Maintenance": ["Inspection", "Repair"],
        "Inspection": ["Maintenance", "Tools", "Parts"],
        "Repair": ["Maintenance", "Parts", "Quality Check"],
        "Tools": ["Inspection"],
        "Parts": ["Inspection", "Repair"],
        "Quality Check": ["Repair"]
    }

    print("\n=== GRAPH STRUCTURE ===")

    for node, neighbors in graph.items():
        print(node, ":", ", ".join(neighbors))

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")

    start = "Maintenance"

    # BFS visits Inspection and Repair before moving
    # to sections that are farther from Maintenance.
    print("Starting node:", start)
    print("Original traversal:", " -> ".join(bfs(graph, start)))

    # Add a new section and connect it to Quality Check.
    graph["Documentation"] = ["Quality Check"]
    graph["Quality Check"].append("Documentation")

    print("\nAdded node: Documentation")
    print("Connected to: Quality Check")
    print("Updated traversal:", " -> ".join(bfs(graph, start)))

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # Test 1: Changing the starting node changes the traversal order.
    print("\nTest 1: Different starting node")
    print("Traversal:", " -> ".join(bfs(graph, "Repair")))

    # Test 2: A missing starting node returns an empty list.
    print("\nTest 2: Missing starting node")
    print("Result:", bfs(graph, "Unknown"))

    # Test 3: An empty graph has no nodes to visit.
    print("\nTest 3: Empty graph")
    print("Result:", bfs({}, "Maintenance"))

    # Test 4: A single-node graph visits only that node.
    print("\nTest 4: Single-node graph")
    print("Result:", bfs({"Maintenance": []}, "Maintenance"))

    # Test 5: A disconnected node cannot be reached
    # from the original starting node.
    print("\nTest 5: Disconnected node")
    graph["Storage"] = []

    result = bfs(graph, "Maintenance")
    print("Traversal:", " -> ".join(result))
    print("Storage reached:", "Storage" in result)

    # BFS has O(V + E) time complexity because each reachable
    # node and its connections are examined during traversal.
    print("\n=== BFS ANALYSIS ===")
    print("BFS visits connected nodes level by level.")
    print("Time complexity: O(V + E)")
    print("Auxiliary space complexity: O(V)")
    print("The visited set prevents repeated visits and cycles.")


if __name__ == "__main__":
    main()


