import tkinter as tk
from tkinter import messagebox
import random

class Minesweeper:
    def __init__(self, root):
        self.root = root
        self.root.title("Minesweeper")
        
        # Game settings
        self.difficulties = {
            'Easy': (9, 9, 10),
            'Medium': (16, 16, 40),
            'Hard': (16, 30, 99)
        }
        
        self.setup_menu()
        
    def setup_menu(self):
        # Clear window
        for widget in self.root.winfo_children():
            widget.destroy()
            
        # Menu frame
        menu_frame = tk.Frame(self.root, bg='#2c3e50', padx=40, pady=40)
        menu_frame.pack(expand=True, fill='both')
        
        title = tk.Label(menu_frame, text="MINESWEEPER", font=('Arial', 32, 'bold'), 
                        bg='#2c3e50', fg='#ecf0f1')
        title.pack(pady=20)
        
        # Difficulty buttons
        for difficulty, (rows, cols, mines) in self.difficulties.items():
            btn = tk.Button(menu_frame, text=f"{difficulty}\n({rows}x{cols}, {mines} mines)",
                           font=('Arial', 14), width=20, height=3,
                           bg='#34495e', fg='#ecf0f1', activebackground='#1abc9c',
                           command=lambda d=difficulty: self.start_game(d))
            btn.pack(pady=10)
    
    def start_game(self, difficulty):
        self.rows, self.cols, self.num_mines = self.difficulties[difficulty]
        self.game_over = False
        self.first_click = True
        self.flags_placed = 0
        
        # Clear window
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Top frame for info
        top_frame = tk.Frame(self.root, bg='#34495e')
        top_frame.pack(side='top', fill='x')
        
        self.mine_label = tk.Label(top_frame, text=f"Mines: {self.num_mines}", 
                                   font=('Arial', 14), bg='#34495e', fg='#ecf0f1')
        self.mine_label.pack(side='left', padx=10, pady=5)
        
        reset_btn = tk.Button(top_frame, text="New Game", font=('Arial', 12),
                             command=lambda: self.start_game(difficulty),
                             bg='#e74c3c', fg='#ecf0f1')
        reset_btn.pack(side='left', padx=10)
        
        menu_btn = tk.Button(top_frame, text="Menu", font=('Arial', 12),
                           command=self.setup_menu,
                           bg='#95a5a6', fg='#ecf0f1')
        menu_btn.pack(side='left', padx=10)
        
        # Game frame
        game_frame = tk.Frame(self.root, bg='#2c3e50')
        game_frame.pack(expand=True)
        
        # Initialize grid
        self.buttons = []
        self.board = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        self.revealed = [[False for _ in range(self.cols)] for _ in range(self.rows)]
        self.flagged = [[False for _ in range(self.cols)] for _ in range(self.rows)]
        
        # Create buttons
        for r in range(self.rows):
            row_buttons = []
            for c in range(self.cols):
                btn = tk.Button(game_frame, text='', width=2, height=1,
                              font=('Arial', 10, 'bold'),
                              bg='#95a5a6', relief='raised')
                btn.grid(row=r, column=c, padx=1, pady=1)
                btn.bind('<Button-1>', lambda e, row=r, col=c: self.left_click(row, col))
                btn.bind('<Button-3>', lambda e, row=r, col=c: self.right_click(row, col))
                row_buttons.append(btn)
            self.buttons.append(row_buttons)
    
    def place_mines(self, first_row, first_col):
        # Place mines avoiding first click position
        mines_placed = 0
        while mines_placed < self.num_mines:
            r = random.randint(0, self.rows - 1)
            c = random.randint(0, self.cols - 1)
            
            # Don't place mine on first click or adjacent cells
            if abs(r - first_row) <= 1 and abs(c - first_col) <= 1:
                continue
            
            if self.board[r][c] != -1:
                self.board[r][c] = -1
                mines_placed += 1
        
        # Calculate numbers
        for r in range(self.rows):
            for c in range(self.cols):
                if self.board[r][c] != -1:
                    count = 0
                    for dr in [-1, 0, 1]:
                        for dc in [-1, 0, 1]:
                            nr, nc = r + dr, c + dc
                            if (0 <= nr < self.rows and 0 <= nc < self.cols and 
                                self.board[nr][nc] == -1):
                                count += 1
                    self.board[r][c] = count
    
    def left_click(self, r, c):
        if self.game_over or self.flagged[r][c] or self.revealed[r][c]:
            return
        
        if self.first_click:
            self.place_mines(r, c)
            self.first_click = False
        
        if self.board[r][c] == -1:
            self.reveal_all_mines()
            self.game_over = True
            messagebox.showinfo("Game Over", "You hit a mine! Game Over!")
            return
        
        self.reveal_cell(r, c)
        self.check_win()
    
    def reveal_cell(self, r, c):
        if (r < 0 or r >= self.rows or c < 0 or c >= self.cols or 
            self.revealed[r][c] or self.flagged[r][c]):
            return
        
        self.revealed[r][c] = True
        btn = self.buttons[r][c]
        btn.config(relief='sunken', bg='#ecf0f1', state='disabled')
        
        if self.board[r][c] == 0:
            btn.config(text='')
            # Reveal adjacent cells
            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    self.reveal_cell(r + dr, c + dc)
        else:
            colors = ['', '#0000ff', '#008000', '#ff0000', '#000080', 
                     '#800000', '#008080', '#000000', '#808080']
            btn.config(text=str(self.board[r][c]), 
                      fg=colors[self.board[r][c]])
    
    def right_click(self, r, c):
        if self.game_over or self.revealed[r][c]:
            return
        
        if self.flagged[r][c]:
            self.flagged[r][c] = False
            self.buttons[r][c].config(text='', bg='#95a5a6')
            self.flags_placed -= 1
        else:
            if self.flags_placed >= self.num_mines:
                return
            self.flagged[r][c] = True
            self.buttons[r][c].config(text='🚩', fg='red', bg='#f39c12')
            self.flags_placed += 1
        
        self.mine_label.config(text=f"Mines: {self.num_mines - self.flags_placed}")
        self.check_win()
    
    def reveal_all_mines(self):
        for r in range(self.rows):
            for c in range(self.cols):
                if self.board[r][c] == -1:
                    self.buttons[r][c].config(text='💣', bg='#e74c3c', 
                                             state='disabled')
    
    def check_win(self):
        if self.first_click:
            return
        
        # Check if all non-mine cells are revealed
        for r in range(self.rows):
            for c in range(self.cols):
                if self.board[r][c] != -1 and not self.revealed[r][c]:
                    return
        
        self.game_over = True
        messagebox.showinfo("Congratulations!", "You won! All mines found!")

if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("600x600")
    root.resizable(False, False)
    game = Minesweeper(root)
    root.mainloop()
