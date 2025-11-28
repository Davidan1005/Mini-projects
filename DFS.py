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

treegraph = {
    "A": ["B", "C"],
    "B": ["A","D","E"],
    "C": ["A","F","G"],
    "D": ["B"],
    "E": ["B"],
    "F": ["C","H"],
    "G": ["C","I"],
    "H": ["F"],
    "I": ["G"]
}

def DFS(start, goal):
    visit_options = []
    visited = [start]
    current = start
    print("we are at node "+current)

    while current != goal:
        neighbours = treegraph[current]

        unvisited_neighbours = []
        for neighbour in neighbours:
            if neighbour not in visited:
                unvisited_neighbours.append(neighbour)

        visit_options.append(unvisited_neighbours)

        
                

        for option in visit_options:
            if len(option)>0:
                current=option.pop(0)
                
            else:
                visit_options.remove(option)

        print("We are at node "+ current)
        print(visit_options)
        visited.append(current)

   



DFS("A","D")