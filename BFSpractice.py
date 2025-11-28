graph = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E"]

}

visited = []
queue = []

def BFS(start, goal):
    
    visited.append(start)
    print("we are at node "+start)

    if start == goal:
        print("We are at the goal")
        return 0
    
    for neighbour in graph[start]:
        if neighbour not in visited:
            queue.append(neighbour)

    start = queue.pop(0)

    BFS(start,goal)

        
BFS("A","F")