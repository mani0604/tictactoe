import tkinter as tk
import random

class TicTacToe:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Tic Tac Toe")
        self.window.configure(bg="#1e1e1e")
        
        self.player1 = ""
        self.player2 = "Computer"
        self.scores = {}
        
        self.main_menu()
        self.window.mainloop()

    def main_menu(self):
        for widget in self.window.winfo_children():
            widget.destroy()
        
        tk.Label(self.window, text="Tic Tac Toe", font=("Arial", 24), bg="#1e1e1e", fg="white").pack(pady=20)
        tk.Button(self.window, text="Single Player", font=("Arial", 14), command=self.start_single_player).pack(pady=10)
        tk.Button(self.window, text="Two Players", font=("Arial", 14), command=self.start_two_players).pack(pady=10)

    def start_single_player(self):
        self.player1 = self.get_player_name("Enter your name:")
        self.player2 = "Computer"
        self.scores = {self.player1: 0, self.player2: 0}
        self.start_game()

    def start_two_players(self):
        self.player1 = self.get_player_name("Enter Player 1 name:")
        self.player2 = self.get_player_name("Enter Player 2 name:")
        self.scores = {self.player1: 0, self.player2: 0}
        self.start_game()

    def get_player_name(self, prompt):
        name_window = tk.Toplevel(self.window)
        name_window.title("Player Name")
        tk.Label(name_window, text=prompt, font=("Arial", 14)).pack(pady=10)
        name_entry = tk.Entry(name_window, font=("Arial", 14))
        name_entry.pack(pady=5)
        
        def submit_name():
            name_window.name = name_entry.get() or "Player"
            name_window.destroy()
        
        tk.Button(name_window, text="OK", font=("Arial", 12), command=submit_name).pack(pady=10)
        self.window.wait_window(name_window)
        return name_window.name

    def start_game(self):
        for widget in self.window.winfo_children():
            widget.destroy()
        
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.current_player = self.player1
        
        self.score_label = tk.Label(self.window, text=f"{self.player1} (X): {self.scores[self.player1]}   {self.player2} (O): {self.scores[self.player2]}", font=("Arial", 14), bg="#1e1e1e", fg="white")
        self.score_label.pack(pady=10)
        
        self.buttons = []
        board_frame = tk.Frame(self.window, bg="#1e1e1e")
        board_frame.pack()
        
        for i in range(3):
            row = []
            for j in range(3):
                btn = tk.Button(board_frame, text="", font=("Arial", 24), width=5, height=2, command=lambda r=i, c=j: self.make_move(r, c))
                btn.grid(row=i, column=j, padx=5, pady=5)
                row.append(btn)
            self.buttons.append(row)
        
        tk.Button(self.window, text="Reset", font=("Arial", 14), command=self.reset_game).pack(pady=10)
        tk.Button(self.window, text="Exit", font=("Arial", 14), command=self.main_menu).pack(pady=10)
    
    def make_move(self, row, col):
        if self.board[row][col] == "":
            self.board[row][col] = "X" if self.current_player == self.player1 else "O"
            self.buttons[row][col].config(text=self.board[row][col], fg="red" if self.board[row][col] == "X" else "blue")
            
            if self.check_winner():
                self.scores[self.current_player] += 1
                self.update_score()
                self.start_game()
                return
            
            if all(all(cell != "" for cell in row) for row in self.board):
                self.start_game()
                return
            
            self.current_player = self.player2 if self.current_player == self.player1 else self.player1
            
            if self.current_player == "Computer":
                self.computer_move()
    
    def computer_move(self):
        empty_cells = [(i, j) for i in range(3) for j in range(3) if self.board[i][j] == ""]
        if empty_cells:
            row, col = random.choice(empty_cells)
            self.make_move(row, col)
    
    def check_winner(self):
        for row in self.board:
            if row[0] == row[1] == row[2] and row[0] != "":
                return True
        for col in range(3):
            if self.board[0][col] == self.board[1][col] == self.board[2][col] and self.board[0][col] != "":
                return True
        if self.board[0][0] == self.board[1][1] == self.board[2][2] and self.board[0][0] != "":
            return True
        if self.board[0][2] == self.board[1][1] == self.board[2][0] and self.board[0][2] != "":
            return True
        return False
    
    def update_score(self):
        self.score_label.config(text=f"{self.player1} (X): {self.scores[self.player1]}   {self.player2} (O): {self.scores[self.player2]}")
    
    def reset_game(self):
        self.scores = {self.player1: 0, self.player2: 0}
        self.start_game()

TicTacToe()
