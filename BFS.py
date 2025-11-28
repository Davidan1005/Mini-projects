graph = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E"]

}

graph2 = {
    "A": ["B"],
    "B": ["A","E"],
    "C": ["E","D"],
    "D": ["C","E","F"],
    "E": ["B","C","D","G","H"],
    "F": ["D"],
    "G": ["E"],
    "H": ["E"]
}

queue = []
visited = []

def BSF(start, goal):

    print("we are at node "+ start)
    visited.append(start)

    if start == goal:
        print("We found the goal")
        return

    for neighbour in graph[start]:
        if neighbour not in visited:
            queue.append(neighbour)

    start = queue.pop(0)
    # visited.append(start)

    BSF(start,goal)


def BFS2(start, goal):
    
    queue.append(start)

    while len(queue) > 0:
        value = queue.pop(0)

        if value in visited: continue

        if value == goal: 
            print(f"We found node {goal}")
            break

        print(f"Visiting {value}")
        visited.append("A")

        for i in graph[value]:
            queue.append(i)
        
BFS2("A", "F")




    
    



# print(BSF("A","F"))
        

    
    




    