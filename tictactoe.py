import random


class Tiktactoe ():
    def __init__(self):
        self.board = [["#", "#", "#"], ["#", "#", "#"], ["#", "#", "#"]]
        self.player1 = "X"
        self.player2 = "O"
        self.active_player = self.player1
        self.other_player = self.player2
        self.game_on = True
        self.moves_made = []
        self.move = 0
        self.possible_moves = [['0', '0'], ['0', '1'], ['0', '2'], ['1', '0'], [
            '1', '1'], ['1', '2'], ['2', '0'], ['2', '1'], ['2', '2']]

    def print_board(self):
        for row in self.board:
            print(str(row) + "\n")

    def make_move(self):
        y_coordinate = input("what row would you like to play to?\n")
        x_coordinate = input("what column would you like to play to?\n")

        if self.board[int(y_coordinate)-1][int(x_coordinate) - 1] == "#":
            self.board[int(y_coordinate)-1][int(x_coordinate) -
                                            1] = self.active_player

            self.move = [str(int(y_coordinate)-1), str(int(x_coordinate)-1)]
            self.moves_made.append(self.move)

        else:
            print("You can't play there")
            self.make_move()

    def check_win(self):

        # This checks if you won by getting taking a row
        row_set = ()
        for row in self.board:
            if row[0] and row[1] and row[2] != "#":
                row_set = set(row)
                if len(row_set) == 1:
                    print(self.other_player+" won")
                    self.game_on = False

        # Very crudely checks if you won by taking a column
        for i in range(3):
            if self.board[0][i] and self.board[1][i] and self.board[2][i] != "#":
                if self.board[0][i] == self.board[1][i] == self.board[2][i]:
                    print(self.other_player+" won")
                    self.game_on = False

        # crudely checks if you won by taking a diagonal
        if self.board[1][1] != "#":
            if self.board[0][0] == self.board[1][1] == self.board[2][2]:
                # print(self.other_player + " won")
                print("The game is over!")
                self.game_on = False
            elif self.board[0][2] == self.board[1][1] == self.board[2][0]:
                # print(self.other_player + " won")
                print("The game is over!")
                self.game_on = False

        # Checks if the game is a draw
        count = 0
        for row in self.board:
            for square in row:
                if square != "#":
                    count += 1
        if count == 9:
            print("The game is a draw")
            self.game_on = False

    def start(self):
        while self.game_on == True:
            self.print_board()
            print(self.active_player + " make a move")
            self.make_move()
            if self.active_player == self.player1:
                self.active_player = self.player2
                self.other_player = self.player1
            else:
                self.active_player = self.player1
                self.other_player = self.player2

            self.check_win()

    def play_bot1(self):
        player = input("What would you like to play as")

        if player.lower() == "x":
            while self.game_on == True:
                self.print_board()
                print(player + " make a move")
                self.make_move()
                self.possible_moves.remove(self.move)

                bot_move = random.choice(self.possible_moves)
                self.board[int(bot_move[0])][int(bot_move[1])] = "o"

                self.check_win()
                self.print_board()

        if player.lower() == "o":
            pass


# Functionality I want to add:
# Add win conditions DONE
# make it impossible for players to play the wrong thing DONE
# make an Ai system
# Add draw conditions DONE
game1 = Tiktactoe()
game1.play_bot1()
