import random


class Puzzle():

    def __init__(self):
        self.puzzle = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]


        self.neighbours = {(0, 0): ((0, 1), (1, 0)),
                           (0, 1): ((0, 0), (1, 1), (0, 2)),
                           (0, 2): ((0, 1), (1, 2)),
                           (1, 0): ((0, 0), (1, 1), (2, 0)),
                           (1, 1): ((0, 1), (1, 0), (1, 2), (2, 1)),
                           (1, 2): ((0, 2), (1, 1), (2, 2)),
                           (2, 0): ((1, 0), (2, 1)),
                           (2, 1): ((1, 1), (2, 0), (2, 2)),
                           (2, 2): ((1, 2), (2, 1))}

        self.solved_puzzle = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
        self.solved_border_order = [1, 2, 3, 6, 8, 5, 7, 4]

        self.corners = [(0, 0), (0, 2), (2, 0), (2, 2)]
        self.edges = [(0, 1), (1, 0), (1, 2), (2, 1)]
        self.middle = [(1, 1)]
        self.reverse_solved_border_order_coords = [
            (0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (1, 2), (0, 2), (0, 1)]
        self.solved_border_order_coords = self.reverse_solved_border_order_coords[::-1]
        

    def display_puzzle(self):
        for row in self.puzzle:
            print(row)
        print("\n")

    def randomise_puzzle(self):
        digits = [1, 2, 3, 4, 5, 6, 7, 8, 0]
        random.shuffle(digits)

        for row in range(3):
            for column in range(3):

                self.puzzle[row][column] = digits.pop()

    def check_tile_position(self, tile):
        for row in range(3):
            for column in range(3):
                if self.puzzle[row][column] == tile:
                    return (row, column)

    def check_tile_neighbours(self, tile):
        """This guy returns coordinates of neighbours"""
        tile_position = self.check_tile_position(tile)
        neighbours = self.neighbours[tile_position]
        return neighbours

    def access_tile(self, tile_coordinates: tuple):
        return self.puzzle[tile_coordinates[0]][tile_coordinates[1]]

    def swap(self, tile1, tile2):
        # I Made it display the puzzle after every swap operation
        if self.check_tile_position(tile1) in self.check_tile_neighbours(tile2):
            if tile1 == 0 or tile2 == 0:
                tile1_coordinates = self.check_tile_position(tile1)
                tile2_coordinates = self.check_tile_position(tile2)

                self.puzzle[tile1_coordinates[0]][tile1_coordinates[1]] = tile2
                self.puzzle[tile2_coordinates[0]][tile2_coordinates[1]] = tile1

                self.display_puzzle()
            else:
                print("Invalid swap")

    def center_zero(self):
        zero_coordinates = self.check_tile_position(0)
        zero_neighbours = self.check_tile_neighbours(0)

        if zero_coordinates in self.corners:
            for neighbour in zero_neighbours:
                if neighbour in self.edges:
                    self.swap(0, self.access_tile(neighbour))
                    self.swap(0, self.access_tile((1, 1)))
                    break

        if zero_coordinates in self.edges:
            self.swap(0, self.access_tile((1, 1)))

        if zero_coordinates in self.middle:
            self.display_puzzle()

    def get_reverse_border_order(self):
        reversed_border_order = []
        for coordinate in self.reverse_solved_border_order_coords:
            reversed_border_order.append(self.access_tile(coordinate))
        return reversed_border_order

    def get_border_order(self):
        reverse_border_order = self.get_reverse_border_order()
        border_order = reverse_border_order[::-1]
        return border_order

    def get_optimal_edge(self):
        edges = []
        for edge in self.edges:
            edges.append(self.puzzle[edge[0]][edge[1]])
        optimal_edge = None
        for tile in self.solved_border_order:
            if tile in edges:
                optimal_edge = tile
        return optimal_edge

    def check_border_solved(self):

        """Checks if the borders are solved"""
        order1 = self.get_border_order()

        for i in range(9):
            if order1 == self.solved_border_order:
                return True
            else:
                order1.insert(0,order1.pop())

        return False
    
    def check_next_tile(self,tile):
        """This guy checks the next tile inn the specified border order"""
        tile_coords = self.check_tile_position(tile)
        next_tile_index = self.solved_border_order_coords.index(tile_coords) -7
        next_tile_coords = self.solved_border_order_coords[next_tile_index]

        return self.access_tile(next_tile_coords)

    def clockwise_rotate(self):
        if self.check_tile_position(0) not in self.middle:

            border_order = self.get_border_order()
            
            border_order.insert(0,border_order.pop())
            
            self.puzzle[0][0] = border_order[7]
            self.puzzle[0][1] = border_order[0]
            self.puzzle[0][2] = border_order[1]
            self.puzzle[1][2] = border_order[2]
            self.puzzle[2][2] = border_order[3]
            self.puzzle[2][1] = border_order[4]
            self.puzzle[2][0] = border_order[5]
            self.puzzle[1][0] = border_order[6]
            self.display_puzzle()

    def place_at_top_right(self,tile):
        """Places a tile at the bottom left corner so a tile can be placed after it"""
        if self.check_tile_position(tile) == (1,1):
            self.center_zero()
            self.swap(self.get_optimal_edge(),0)

        while self.check_tile_position(tile) != (0,2):
            self.clockwise_rotate()

    # def pick_optimal_neighbour(self,tile):
    #     neighbours = 


    def make_space_at_right_edge(self):
        while self.access_tile((1,2)) != 0:
            if self.check_tile_position(0) in self.corners:
                self.swap(0,self.get_optimal_edge())
            if self.check_tile_position(0) in self.edges:
                self.swap(0,self.access_tile((0,0)))
            if self.check_tile_position(0) == (1,1):
                self.swap(0,self.access_tile((1,2)))

            self.display_puzzle()

    def sort_border_order(self):
        solution_key = [1, 2, 3, 6, 8, 5, 7, 4]
        solved = 0


        while self.check_border_solved() == False:
            current_tile = solution_key[solved]
            current_coords = self.check_tile_position(current_tile)

            next_tile = self.check_next_tile(current_tile)

            if next_tile == solution_key[solved -7]:
                continue
            else:
                self.place_at_top_right(current_tile)
                self.make_space_at_right_edge()

    
            break

    
        


puzzle1 = Puzzle()

puzzle1.randomise_puzzle()

puzzle1.display_puzzle()


puzzle1.make_space_at_right_edge()
