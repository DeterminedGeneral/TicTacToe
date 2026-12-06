import os
import time
import random

class Game:
    def __init__(self):
        self.easy = {
            "name": "easy",
            "wins": 0,
            "ties": 0,
            "loses": 0
        }
        self.medium = {
            "name": "medium",
            "wins": 0,
            "ties": 0,
            "loses": 0
        }
        self.hard = {
            "name": "hard",
            "wins": 0,
            "ties": 0,
            "loses": 0
        }
        self.player_1 = {
            "name": None,
            "wins": 0,
            "ties": 0,
            "loses": 0
        }
        self.player_2 = {
            "name": None,
            "wins": 0,
            "ties": 0,
            "loses": 0
        }
        self.grid = [
            ["","",""],
            ["","",""],
            ["","",""]
        ]
    
    def checkWin(self, position, piece):
        position = int(position)
        x_axis = (position - 1) // 3
        y_axis = (position - 1) % 3

        x_axis_temp = x_axis
        y_axis_temp = y_axis

        positions = set()
        positions.add(str(x_axis)+","+str(y_axis))

        # Up
        for i in range(0,3):
            x_axis_temp -= 1
            if (x_axis_temp > -1 and x_axis_temp < 3):
                if (self.grid[x_axis_temp][y_axis] == piece):
                    positions.add(str(x_axis_temp)+","+str(y_axis))
                else:
                    break
            else:
                break

        # Down

        x_axis_temp = x_axis
        for i in range(0,3):
            x_axis_temp += 1
            if (x_axis_temp > -1 and x_axis_temp < 3):
                if (self.grid[x_axis_temp][y_axis] == piece):
                    positions.add(str(x_axis_temp)+","+str(y_axis))
                else:
                    break
            else:
                break

        if len(positions) == 3:
            return True
        positions = set()
        positions.add(str(x_axis)+","+str(y_axis))

        # Left    
        for i in range(0,3):
            y_axis_temp -= 1
            if (y_axis_temp > -1 and y_axis_temp < 3):
                if (self.grid[x_axis][y_axis_temp] == piece):
                    positions.add(str(x_axis)+","+str(y_axis_temp))
                else:
                    break
            else:
                break

        # Right
        y_axis_temp = y_axis
        for i in range(0,3):
            y_axis_temp += 1
            if (y_axis_temp > -1 and y_axis_temp < 3):
                if (self.grid[x_axis][y_axis_temp] == piece):
                    positions.add(str(x_axis)+","+str(y_axis_temp))
                else:
                    break
            else:
                break

        if len(positions) == 3:
            return True
        positions = set()
        positions.add(str(x_axis)+","+str(y_axis))

        # Diagonal up right  
        y_axis_temp = y_axis
        x_axis_temp = x_axis
        for i in range(0,3):
            y_axis_temp += 1
            x_axis_temp -= 1
            if (y_axis_temp > -1 and y_axis_temp < 3 and x_axis_temp > -1 and x_axis_temp < 3):
                if (self.grid[x_axis_temp][y_axis_temp] == piece):
                    positions.add(str(x_axis_temp)+","+str(y_axis_temp))
                else:
                    break
            else:
                break

        # Diagonal down left
        y_axis_temp = y_axis
        x_axis_temp = x_axis
        for i in range(0,3):
            y_axis_temp -= 1
            x_axis_temp += 1
            if (y_axis_temp > -1 and y_axis_temp < 3 and x_axis_temp > -1 and x_axis_temp < 3):
                if (self.grid[x_axis_temp][y_axis_temp] == piece):
                    positions.add(str(x_axis_temp)+","+str(y_axis_temp))
                else:
                    break
            else:
                break
        
        if len(positions) == 3:
            return True
        positions = set()
        positions.add(str(x_axis)+","+str(y_axis))

        # Diagonal up left
        y_axis_temp = y_axis
        x_axis_temp = x_axis
        for i in range(0,3):
            y_axis_temp -= 1
            x_axis_temp -= 1
            if (y_axis_temp > -1 and y_axis_temp < 3 and x_axis_temp > -1 and x_axis_temp < 3):
                if (self.grid[x_axis_temp][y_axis_temp] == piece):
                    positions.add(str(x_axis_temp)+","+str(y_axis_temp))
                else:
                    break
            else:
                break

        # Diagonal down right
        y_axis_temp = y_axis
        x_axis_temp = x_axis
        for i in range(0,3):
            y_axis_temp += 1
            x_axis_temp += 1
            if (y_axis_temp > -1 and y_axis_temp < 3 and x_axis_temp > -1 and x_axis_temp < 3):
                if (self.grid[x_axis_temp][y_axis_temp] == piece):
                    positions.add(str(x_axis_temp)+","+str(y_axis_temp))
                else:
                    break
            else:
                break
        
        if len(positions) == 3:
            return True

        return False
    
    def checkDraw(self):
        for row in self.grid:
            for item in row:
                if item == "":
                    return False
        return True

    def placePiece(self, piece, position):
        position = int(position)
        x_axis = (position - 1) // 3
        y_axis = (position - 1) % 3
        if self.grid[x_axis][y_axis] != "":
            print("You cannot place a piece on another piece")
            time.sleep(3)
            return False
        self.grid[x_axis][y_axis] = piece
        return True

    def opponentPlay(self, yourPiece, opponentPiece, playAgainst):
        if playAgainst == self.player_2:
            os.system('cls')
            print(self.player_1["name"]+" (Opponent): " +yourPiece)
            print(self.player_2["name"]+" (You): " +opponentPiece)
            print("\n")
            self.drawBoard()
            print("What position do you want to place your piece? (Positions like that of a num pad)")
            menuInput = input("Input: ")
            if menuInput in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
                success = self.placePiece(opponentPiece, menuInput)
                if (success):
                    win = self.checkWin(menuInput, opponentPiece)
                    if win: 
                      os.system('cls')
                      self.drawBoard()
                      print("\n"+self.player_2["name"]+ " has won the game!")
                      self.incrementWin(self.player_2, self.player_1)
                      time.sleep(3)
                      self.startMenu()
                    draw = self.checkDraw()
                    if draw:
                      os.system('cls')
                      self.drawBoard()
                      print("\nThe game was a draw!")
                      self.incrementWin(self.player_2, self.player_1, True)
                      time.sleep(3)
                      self.startMenu()
                    self.game(yourPiece, opponentPiece, playAgainst)
                else:
                    self.opponentPlay(yourPiece, opponentPiece, playAgainst)
        elif playAgainst == self.easy:
            possible_positions = []
            index = 0
            for row in self.grid:
                for item in row:
                    index += 1
                    if item == "":
                        possible_positions.append(index)
            random_item = random.choice(possible_positions)
            success = self.placePiece(opponentPiece, random_item)
            if (success):
                win = self.checkWin(random_item, opponentPiece)
                os.system('cls')
                self.drawBoard()
                time.sleep(3)
                if win:
                    print("\nYou have lost the game!")
                    self.incrementWin(None, playAgainst)
                    time.sleep(3)
                    self.startMenu()
                draw = self.checkDraw()
                if draw:
                    print("\nThe game was a draw!")
                    self.incrementWin(playAgainst, None, True)
                    time.sleep(3)
                    self.startMenu()
                self.game(yourPiece, opponentPiece, playAgainst)
        elif playAgainst == self.medium:
            possible_positions = []
            index = 0
            for row in self.grid:
                for item in row:
                    index += 1
                    if item == "":
                        possible_positions.append(index)
            selected_item = -1
            for item in possible_positions:
                potential_win = self.checkWin(item, opponentPiece)
                if potential_win:
                    selected_item = item
                    break
            if selected_item == -1:
                for item in possible_positions:
                    opponent_potential_win = self.checkWin(item, yourPiece)
                    if opponent_potential_win:
                        selected_item = item
                        break
            time.sleep(3)
            if selected_item == -1:
                selected_item = random.choice(possible_positions)
            success = self.placePiece(opponentPiece, selected_item)
            if (success):
                win = self.checkWin(selected_item, opponentPiece)
                os.system('cls')
                self.drawBoard()
                time.sleep(3)
                if win:
                    print("\nYou have lost the game!")
                    self.incrementWin(None, playAgainst)
                    time.sleep(3)
                    self.startMenu()
                draw = self.checkDraw()
                if draw:
                    print("\nThe game was a draw!")
                    self.incrementWin(playAgainst, None, True)
                    time.sleep(3)
                    self.startMenu()
                self.game(yourPiece, opponentPiece, playAgainst)
        else:
            possible_positions = []
            index = 0
            for row in self.grid:
                for item in row:
                    index += 1
                    if item == "":
                        possible_positions.append(index)
            selected_item = -1
            for item in possible_positions:
                potential_win = self.checkWin(item, opponentPiece)
                if potential_win:
                    selected_item = item
                    break
            if selected_item == -1:
                for item in possible_positions:
                    opponent_potential_win = self.checkWin(item, yourPiece)
                    if opponent_potential_win:
                        selected_item = item
                        break    
            time.sleep(3)
            if selected_item == -1:
                if len(possible_positions) == 9:
                    selected_item = 7
                elif len(possible_positions) == 8 and 5 in possible_positions:
                    selected_item = 5
                elif len(possible_positions) == 6 and 4 in possible_positions:
                    selected_item = 4
                elif len(possible_positions) == 6 and 6 in possible_positions:
                    selected_item = 6
                elif len(possible_positions) == 7 and (1 not in possible_positions or 2 not in possible_positions or 4 not in possible_positions) and 9 in possible_positions:
                    selected_item = 9
                elif len(possible_positions) == 7 and (6 not in possible_positions or 8 not in possible_positions or 9 not in possible_positions) and 1 in possible_positions:
                    selected_item = 1
                elif len(possible_positions) == 5 and (6 not in possible_positions or 8 not in possible_positions or 9 not in possible_positions) and 3 in possible_positions:
                    selected_item = 3
                elif len(possible_positions) == 5 and (1 not in possible_positions or 2 not in possible_positions or 4 not in possible_positions) and 3 in possible_positions:
                    selected_item = 3
                elif len(possible_positions) == 7 and (3 not in possible_positions) and 1 in possible_positions:
                    selected_item = 1
                elif len(possible_positions) == 5 and (3 not in possible_positions) and 9 in possible_positions:
                    selected_item = 9
                else:
                  selected_item = random.choice(possible_positions)
            success = self.placePiece(opponentPiece, selected_item)
            if (success):
                win = self.checkWin(selected_item, opponentPiece)
                os.system('cls')
                self.drawBoard()
                time.sleep(3)
                if win:
                    print("\nYou have lost the game!")
                    self.incrementWin(None, playAgainst)
                    time.sleep(3)
                    self.startMenu()
                draw = self.checkDraw()
                if draw:
                    print("\nThe game was a draw!")
                    self.incrementWin(playAgainst, None, True)
                    time.sleep(3)
                    self.startMenu()
                self.game(yourPiece, opponentPiece, playAgainst)
    

    def drawBoard(self):
        o = {
            1: " OOO ",
            2: "O   O",
            3: "O   O",
            4: "O   O",
            5: " OOO ",
        }
        x = {
            1: "X   X",
            2: " X X ",
            3: "  X  ",
            4: " X X ",
            5: "X   X",
        }

        for i in range(1, 16):
            positions = ["     ","     ","     "]
            index = i
            x_axis = 0
            while index > 5:
                index -= 5
                x_axis += 1

            for i_ in range(0, 3):
                if (self.grid[x_axis][i_] == "O"):
                    positions[i_] = o[index]
                elif (self.grid[x_axis][i_] == "X"):
                    positions[i_] = x[index]
            
            print(positions[0]+     "|" +positions[1]+   "|" +positions[2])
            if (i % 5 == 0 and i < 15):
                print("-----|-----|-----")

    def game(self, yourPiece, opponentPiece, playAgainst):
        os.system('cls')
        if playAgainst == self.player_2:
            print(self.player_1["name"]+" (You): " +yourPiece)
            print(self.player_2["name"]+" (Opponent): " +opponentPiece)
        else:
            print("You: " +yourPiece)
            print("Opponent: " +opponentPiece)
        print("\n")
        self.drawBoard()
        print("What position do you want to place your piece? (Positions like that of a num pad)")
        menuInput = input("Input: ")
        if menuInput in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
            success = self.placePiece(yourPiece, menuInput)
            if (success):
                win = self.checkWin(menuInput, yourPiece)
                if win: 
                  os.system('cls')
                  self.drawBoard()
                  if playAgainst == self.player_2:
                    print("\n"+self.player_1["name"]+" You have won the game!")
                    self.incrementWin(self.player_1,self.player_2)
                  else:
                    print("\nYou have won the game!")
                    self.incrementWin(playAgainst)
                  time.sleep(3)
                  self.startMenu()
                draw = self.checkDraw()
                if draw:
                  os.system('cls')
                  self.drawBoard()
                  if playAgainst == self.player_2:
                    self.incrementWin(self.player_1,self.player_2, True)
                  else: 
                    self.incrementWin(playAgainst, None, True)
                  print("\nThe game was a draw!")
                  time.sleep(3)
                  self.startMenu()
                self.opponentPlay(yourPiece, opponentPiece, playAgainst)
            else:
                self.game(yourPiece, opponentPiece, playAgainst)

    def gamePieces(self, playAgainst):
        os.system('cls')
        if playAgainst == self.player_2:
            print("What piece would " +self.player_1["name"]+ " like to play as? (X goes First and O goes Second)")
        else:
            print("What piece would you like to play as? (X goes First and O goes Second)")
        print("\n1: X")
        print("2: O")
        print("3: Random")
        menuInput = input("Input: ")
        os.system('cls')
        if menuInput == "1":
            yourPiece = "X"
            opponentPiece = "O"
            self.game(yourPiece, opponentPiece, playAgainst)
        elif menuInput == "2":
            yourPiece = "O"
            opponentPiece = "X"
            self.drawBoard()
            self.opponentPlay(yourPiece, opponentPiece, playAgainst)
        elif menuInput == "3":
            pieces = ["X", "O"]
            yourPiece = random.choice(pieces)
            if (yourPiece == "X"):
                opponentPiece = "O"
                self.game(yourPiece, opponentPiece, playAgainst)
            else:
                opponentPiece = "X"
                self.drawBoard()
                self.opponentPlay(yourPiece, opponentPiece, playAgainst)
        else:
            print("\nInvalid Input")
            time.sleep(1)
            self.gamePieces(playAgainst)

    def playSettings(self):   
        playAgainst = ""
        os.system('cls')
        print("Who would you like to play against?")
        print("\n1: Pass and Play")
        print("2: Easy Bot")
        print("3: Medium Bot")
        print("4: Hard Bot")
        print("5: Back")
        menuInput = input("Input: ")
        if (menuInput == "1"):
            playAgainst = self.player_2
            self.namePlayers()
        elif (menuInput == "2"):
            playAgainst = self.easy
        elif (menuInput == "3"):
            playAgainst = self.medium
        elif (menuInput == "4"):
            playAgainst = self.hard
        elif (menuInput == "5"):
            self.startMenu()
        else:
            print("\nInvalid Input")
            time.sleep(1)
            self.playSettings()
        self.gamePieces(playAgainst)
    
    def namePlayers(self):
        os.system('cls')
        self.player_1["name"] = input("Player 1 Name: ")
        self.player_2["name"] = input("Player 2 Name: ")
    
    def incrementWin(self, winner=None, loser=None, tie=None):
        if not tie:
            if winner:
              winner["wins"] += 1
            if loser:
              loser["loses"] += 1
        else:
            if winner:
              winner["ties"] += 1
            if loser:
              loser["ties"] += 1

    def startMenu(self):
        self.grid = [
            ["","",""],
            ["","",""],
            ["","",""]
        ]
        os.system('cls')
        print("TicTacToe is a game where you have to get three in a row of your piece (X or O) in order to win and block your opponent from doing the same. This python project is over 500 Lines of Code and took an immense amount of effort.")
        print("-"*10)
        if (self.player_1["name"] and self.player_2["name"]):
            print("\n"+self.player_1["name"])
            print("\nWins: "+str(self.player_1["wins"]))
            print("Ties: "+str(self.player_1["ties"]))
            print("Loses: "+str(self.player_1["loses"]))
            print("\n"+self.player_2["name"])
            print("\nWins: "+str(self.player_2["wins"]))
            print("Ties: "+str(self.player_2["ties"]))
            print("Loses: "+str(self.player_2["loses"]))
            print("-"*10)
        print("\nEasy Bot")
        print("\nWins: "+str(self.easy["wins"]))
        print("Ties: "+str(self.easy["ties"]))
        print("Loses: "+str(self.easy["loses"]))
        print("-"*10)
        print("\nMedium Bot")
        print("\nWins: "+str(self.medium["wins"]))
        print("Ties: "+str(self.medium["ties"]))
        print("Loses: "+str(self.medium["loses"]))
        print("-"*10)
        print("\nHard Bot")
        print("\nWins: "+str(self.hard["wins"]))
        print("Ties: "+str(self.hard["ties"]))
        print("Loses: "+str(self.hard["loses"]))
        print("-"*10)
        print("\n1: Start")
        print("2: Quit")
        menuInput = input("Input: ")
        if (menuInput == "1"):
            os.system('cls')
        elif (menuInput == "2"):
            os.system('cls')
            exit()
        else:
            print("\nInvalid Input")
            time.sleep(1)
            self.startMenu()
        self.playSettings()

if __name__ == '__main__':
    game = Game()
    game.startMenu()