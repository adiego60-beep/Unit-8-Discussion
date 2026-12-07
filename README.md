# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explored graph traversal using Breadth-First Search (BFS). I created an equipment maintenance network to demonstrate how different nodes were connected and how BFS moved through those connections.

## Learning Objectives

- Represented a graph using an adjacency list.
- Implemented Breadth-First Search.
- Used a queue to manage graph traversal.
- Analyzed graph traversal behavior and efficiency.
- Tested different edge cases.

## Requirements

### 1. Create a Graph

I created a graph using a Python dictionary as an adjacency list. My original graph contained six nodes: Maintenance, Inspection, Repair, Tools, Parts, and Quality Check. Each node represented a different maintenance section, and the edges represented connections between those sections.

### 2. Perform BFS Traversal

I used `deque` to create a queue that followed the First-In, First-Out (FIFO) principle. I also used a visited set to prevent nodes from being visited more than once.

The original traversal order was:

Maintenance → Inspection → Repair → Tools → Parts → Quality Check

### 3. Add Nodes or Edges

I added Documentation as a seventh node and connected it to Quality Check. I ran the traversal again to see how the additional connection affected the results.

The updated traversal order was:

Maintenance → Inspection → Repair → Tools → Parts → Quality Check → Documentation

### 4. Demonstrate Edge Cases

I included five tests to see how the program handled different situations:

- **Different starting node:** Starting from Repair changed the traversal order.
- **Missing starting node:** The program returned an empty list.
- **Empty graph:** The program returned an empty list without crashing.
- **Single-node graph:** The program returned only the starting node.
- **Disconnected node:** Storage was not visited because it was not connected to the rest of the graph.

### 5. Analyze BFS Behavior

BFS visited nodes level by level instead of following one connection all the way through. The visited set prevented repeated visits, which was important because several nodes shared connections.

The time complexity was O(V + E), where V represented the number of vertices and E represented the number of edges. The auxiliary space complexity was O(V) because the queue and visited set stored nodes throughout the traversal.

### 6. Real-World Graph Example

I chose an equipment maintenance network because it was something I could relate to through my military experience. BFS could help identify connected maintenance sections or resources based on how many connections away they were. DFS could be more useful when troubleshooting an issue that required following a specific chain of dependencies.

## Discussion Board Reflection

Working through this assignment helped me understand how graphs can represent connections between different things rather than just storing information in a specific order. Using a queue made more sense once I saw how BFS moved through the maintenance sections. It also brought back some of the concepts from our earlier assignment on stacks and queues.

One part that required extra attention was keeping track of which nodes had already been visited. Since some of my maintenance sections shared connections, I needed to make sure the program did not keep revisiting them. Using a visited set helped prevent that. I also included several edge cases to see how the program behaved when a node was missing or disconnected.

The biggest difference between BFS and DFS was how they approached the search. BFS explored nearby connections first, while DFS followed one path before backtracking. In a maintenance environment, BFS could help locate connected resources with the fewest steps, while DFS could help investigate a specific chain of problems. Which algorithm worked better depended on what information needed to be found.
