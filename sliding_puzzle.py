import random

test_order1 =[1,2,3,4,5,6,7,8,0]
test_order2 =[3,4,5,6,7,8,0,1,2]

solved_puzzle = [[1,2,3],[4,5,6],[7,8,0]]
solved_border_order = [1,2,3,6,8,5,7,4]
reverse_solved_border_order_coords = [(0,0),(1,0),(2,0),(2,1),(2,2),(1,2),(0,2),(0,1)]

neighbours = {(0,0) : ((0,1),(1,0)),
              (0,1) : ((0,0), (1,1), (0,2)),
              (0,2) : ((0,1),(1,2)),
              (1,0) : ((0,0),(1,1),(2,0)),
              (1,1) : ((0,1), (1,0), (1,2),(2,1)),
              (1,2) : ((0,2),(1,1),(2,2)),
              (2,0) : ((1,0),(2,1)),
              (2,1) : ((1,1),(2,0),(2,2)),
              (2,2) : ((1,2),(2,1))
}

corners = [(0,0),(0,2),(2,0),(2,2)]
edges = [(0,1),(1,0),(1,2),(2,1)]


def show_puzzle(puzzle):
    """Prints the puzzle in a reasonably formatted form"""
    for row in puzzle:
        print(row)
    
    print("\n")

def make_random_puzzle():
    """Generates a random puzzle"""
    all_nums = [1,2,3,4,5,6,7,8,0]
    shuffled_puzzle =[[],[],[]]
    random.shuffle(all_nums)

    for row in shuffled_puzzle:
        for i in range(3):
            if len(row)<3:
                row.append(all_nums.pop())
            else:
                continue
    return shuffled_puzzle

def find_space(puzzle):
    """Locates the space in any puzzle"""
    for row in puzzle:
        for tile in row:
            if tile ==0:
                return [puzzle.index(row),row.index(tile)]
            
def check_border_order(puzzle):
    """Checks the order of the border peices of a puzzle"""
    border_order = [puzzle[0][0],puzzle[0][1],puzzle[0][2],puzzle[1][2],puzzle[2][2],puzzle[2][1],puzzle[2][0],puzzle[1][0]]
    return border_order

def check_equivalence(order1,order2):
    """Checks the equivalence of multiple border orders"""
    for i in range(9):
        if order1 == order2:
            return True
        else:
            order2.insert(0,order2.pop())

    return False

def find_target(target, puzzle):
    """Locates a tile in the puzzle"""
    for row in range(3):
        for tile in range(3):
            if puzzle[row][tile] == target:
                return (row,tile)

def access_tile(puzzle,position):
    """This should just take in a tuple and tell you what tile is at the coordinates the tuple holds"""
    return puzzle[position[0]][position[1]]

def swap(puzzle,position1,position2):
    """Takes 2 tiles at different indices and swaps them"""
    if position1 in neighbours[position2]:
        temp = access_tile(puzzle,position1)
        puzzle[position1[0]][position1[1]] = access_tile(puzzle,position2)
        puzzle[position2[0]][position2[1]] = temp
        

    else:
        print("Those 2 tiles are not neighbours")
    
def clockwise_rotate(puzzle):
    """Rotates the puzzle by 1 clockwise only if 0/space is not in middle"""

    if find_target(0,puzzle) != (1,1): 
        border_order = check_border_order(puzzle)
        border_order.insert(0,border_order.pop())
        puzzle[0][0] = border_order[0]
        puzzle[0][1] = border_order[1]
        puzzle[0][2] = border_order[2]
        puzzle[1][2] = border_order[3]
        puzzle[2][2] = border_order[4]
        puzzle[2][1] = border_order[5]
        puzzle[2][0] = border_order[6]
        puzzle[1][0] = border_order[7]

def empty_middle(puzzle):
    """Puts the enpty tile in the middle"""
    if puzzle[1][1] == 0:
        return True
    else:
        position = find_target(0,puzzle)
    
        if position in edges:
            swap(puzzle,position,(1,1))

        if position in corners:
            clockwise_rotate(puzzle)
            show_puzzle(puzzle)
            empty_middle(puzzle)

def check_next(puzzle, tile):
    """Checks the next tile after a given tile"""
    tile_coords = find_target(tile,puzzle)
    next =  reverse_solved_border_order_coords[reverse_solved_border_order_coords.index(tile_coords)-1]
    return next

def get_edges(puzzle):
    puzzle_edges = [access_tile(puzzle,(0,1)), access_tile(puzzle,(1,0)), access_tile(puzzle,(1,2)), access_tile(puzzle,(2,1))]
    return puzzle_edges

def get_corners(puzzle):
    puzzle_corners = [access_tile(puzzle,(0,0)),access_tile(puzzle,(0,2)), access_tile(puzzle,(2,0)), access_tile(puzzle,(2,2))]
    return puzzle_corners

def choose_middle(puzzle):
    """Picks the tile that should go in the middle"""
    options = get_edges(puzzle)
    best = options[0]
    for option in options:
        if option!=0 and solved_border_order.index(option)> solved_border_order.index(best):
            best = option
    return best

def place_after(puzzle, tile1, tile2):
    """places tile2 after tile1 in the border order"""
    empty_middle(puzzle)
    

    if find_target(tile2,puzzle) in corners:
        show_puzzle(puzzle)
        swap(puzzle,(1,1),find_target(choose_middle(puzzle),puzzle))
        show_puzzle(puzzle)
        clockwise_rotate(puzzle) 
        show_puzzle(puzzle)
        
        space_coordinates = find_target(0,puzzle)
        space_neighbours = neighbours[space_coordinates]
        for neighbour in space_neighbours:
            if neighbour != tile1 or tile2:
                swap(puzzle,neighbour,space_coordinates)
                break

        show_puzzle(puzzle)

        swap(puzzle,(1,1),find_target(0,puzzle))

        show_puzzle(puzzle)

        swap(puzzle,find_target(tile2,puzzle),find_target(0,puzzle))

        while check_next(puzzle,tile1) != find_target(0, puzzle):
            swap(puzzle,find_target(0,puzzle),check_next(puzzle,0))
            show_puzzle(puzzle)

        while find_target(tile1,puzzle) not in corners:
            clockwise_rotate(puzzle)


        show_puzzle(puzzle)
        swap(puzzle,(0,0),(0,1))

        
    
    elif find_target(tile2,puzzle) in edges:
        swap(puzzle,find_target(tile2,puzzle),(1,1))

# I need both the number I am attempting to sort and the 0 to be in columns
    




    

def solve_puzzle(puzzle):

    current_order = check_border_order(puzzle)

    if puzzle == solved_puzzle :
        show_puzzle(puzzle)
        print("The puzzle is solved")
        return 0
    
    else:
        empty_middle(puzzle)

        currentcoords = find_target(solved_border_order[0],puzzle)
        # nextcoords = check_next(puzzle,)


shuffled_puzzle = make_random_puzzle()

print("initial puzzle:")
show_puzzle(shuffled_puzzle)
# solve_puzzle(shuffled_puzzle)
place_after(shuffled_puzzle,1,2)

show_puzzle(shuffled_puzzle)




