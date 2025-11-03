import tkinter as tk
from tkinter import messagebox
import numpy as np
import random

class GameApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Classic Games Collection")
        self.root.geometry("800x900")
        self.root.resizable(True, True)
        
        # Soft color scheme - easier on the eyes
        self.colors = {
            "primary": "#5d7ce0",  # Soft blue
            "primary_dark": "#4a65c7",
            "secondary": "#e87c7c",  # Soft coral
            "background": "#b5b4b3",  # Very light gray, almost white
            "card_bg": "#ffffff",  # Pure white for cards
            "text": "#495057",  # Dark gray for better readability
            "text_light": "#ffffff",
            "border": "#e9ecef",  # Light border color
            "dark_border": "#000000",  # Black
            "success": "#69c57b",  # Soft green
            "warning": "#f0985a",  # Soft orange
            "danger": "#e06767",  # Soft red
            "accent": "#d6e4ff"  # Very light blue for accents
        }
        
        # Configure root background
        self.root.configure(bg=self.colors["background"])
        
        # Win/loss counters for both players
        self.scores = {
            "Tic-Tac-Toe": {"Player 1": 0, "Player 2": 0},
            "Checkers": {"Player 1": 0, "Player 2": 0},
            "Connect Four": {"Player 1": 0, "Player 2": 0},
            "Chess": {"Player 1": 0, "Player 2": 0}
        }
        
        self.current_frame = None
        self.create_main_menu()
    
    def create_main_menu(self):
        # Clear any existing frame
        self.clear_frame()
        
        # Create main menu frame
        self.current_frame = tk.Frame(self.root, bg=self.colors["background"])
        self.current_frame.pack(expand=True, fill="both", padx=20, pady=20)
        
        # Title with soft styling
        title_label = tk.Label(self.current_frame, text="Classic Games Collection", 
                              font=("Segoe UI", 32, "bold"), fg=self.colors["primary"],
                              bg=self.colors["background"])
        title_label.pack(pady=(30, 10))
        
        subtitle_label = tk.Label(self.current_frame, 
                                 text="Choose a game to begin your journey", 
                                 font=("Segoe UI", 14), fg=self.colors["text"],
                                 bg=self.colors["background"])
        subtitle_label.pack(pady=(0, 30))
        
        # Game selection buttons in a grid
        games_frame = tk.Frame(self.current_frame, bg=self.colors["background"])
        games_frame.pack(expand=True, fill="both", pady=(0, 20))
        
        # First row of games
        row1_frame = tk.Frame(games_frame, bg=self.colors["background"])
        row1_frame.pack(expand=True, fill="both", pady=10)
        
        self.create_game_button(row1_frame, "Tic-Tac-Toe", "🎯", self.start_tic_tac_toe)
        self.create_game_button(row1_frame, "Checkers", "⚫", self.start_checkers)
        
        # Second row of games
        row2_frame = tk.Frame(games_frame, bg=self.colors["background"])
        row2_frame.pack(expand=True, fill="both", pady=10)
        
        self.create_game_button(row2_frame, "Connect Four", "🔴", self.start_connect_four)
        self.create_game_button(row2_frame, "Chess", "♞", self.start_chess)
        
        # Score display with rounded corners effect
        score_frame = tk.Frame(self.current_frame, bg=self.colors["background"], 
                              relief="flat", bd=0)
        score_frame.pack(expand=True, fill="x", padx=0, pady=0)
        
        # Add a canvas to create rounded corners effect
        canvas = tk.Canvas(score_frame, width=660, height=180, bg=self.colors["card_bg"], 
                          highlightthickness=0)
        canvas.pack()
        
        # Draw rounded rectangle
        self.create_rounded_rectangle(canvas, 5, 5, 655, 175, 20, 
                                     fill=self.colors["card_bg"], 
                                     outline=self.colors["dark_border"], width=2)
        
        # Add content on top of the canvas
        score_title = tk.Label(score_frame, text="🏆 Overall Scores", 
                              font=("Segoe UI", 18, "bold"), fg=self.colors["primary"],
                              bg=self.colors["card_bg"])
        score_title.place(x=350, y=25, anchor="center")
        
        # Game-specific score labels
        self.score_labels = {}
        scores_inner = tk.Frame(score_frame, bg=self.colors["card_bg"])
        scores_inner.place(x=350, y=105, anchor="center")
        
        for game in self.scores.keys():
            game_frame = tk.Frame(scores_inner, bg=self.colors["card_bg"])
            game_frame.pack(pady=2)
            label = tk.Label(game_frame, 
                           text=f"{game}: P1-{self.scores[game]['Player 1']} : P2-{self.scores[game]['Player 2']}", 
                           font=("Segoe UI", 13), fg=self.colors["text"],
                           bg=self.colors["card_bg"])
            label.pack()
            self.score_labels[game] = label
        
        # Exit button with rounded corners
        exit_btn = self.create_rounded_button(self.current_frame, "Exit Game", 
                            self.colors["danger"], self.colors["text_light"], 
                            self.colors["primary_dark"], 14, self.root.quit)
        exit_btn.pack(pady=10)
    
    def create_rounded_rectangle(self, canvas, x1, y1, x2, y2, radius, **kwargs):
        """Create a rounded rectangle on a canvas"""
        points = [
            x1+radius, y1,
            x2-radius, y1,
            x2, y1,
            x2, y1+radius,
            x2, y2-radius,
            x2, y2,
            x2-radius, y2,
            x1+radius, y2,
            x1, y2,
            x1, y2-radius,
            x1, y1+radius,
            x1, y1,
            x1+radius, y1
        ]
        return canvas.create_polygon(points, **kwargs, smooth=True)
    
    def create_rounded_button(self, parent, text, bg_color, fg_color, active_color, font_size, command):
        """Create a button with rounded corners"""
        button_frame = tk.Frame(parent, bg=self.colors["background"])
        
        # Create canvas for rounded button
        canvas = tk.Canvas(button_frame, width=160, height=50, 
                          bg=self.colors["background"], highlightthickness=0)
        canvas.pack()
        
        # Draw rounded rectangle for button
        button_id = self.create_rounded_rectangle(canvas, 2, 2, 158, 48, 15, 
                                                fill=bg_color, 
                                                outline=self.colors["dark_border"], width=2)
        
        # Add text
        text_id = canvas.create_text(80, 25, text=text, font=("Segoe UI", font_size, "bold"), 
                                   fill=fg_color)
        
        # Bind events
        def on_enter(e):
            canvas.itemconfig(button_id, fill=active_color)
        
        def on_leave(e):
            canvas.itemconfig(button_id, fill=bg_color)
        
        def on_click(e):
            command()
        
        canvas.tag_bind(button_id, "<Enter>", on_enter)
        canvas.tag_bind(button_id, "<Leave>", on_leave)
        canvas.tag_bind(button_id, "<Button-1>", on_click)
        canvas.tag_bind(text_id, "<Enter>", on_enter)
        canvas.tag_bind(text_id, "<Leave>", on_leave)
        canvas.tag_bind(text_id, "<Button-1>", on_click)
        
        return button_frame
    
    def create_game_button(self, parent, text, emoji, command):
        button_frame = tk.Frame(parent, bg=self.colors["background"])
        button_frame.pack(side=tk.LEFT, expand=True, padx=20)
        
        # Create canvas for rounded game button
        canvas = tk.Canvas(button_frame, width=240, height=80, 
                          bg=self.colors["background"], highlightthickness=0)
        canvas.pack()
        
        # Draw rounded rectangle for button
        button_id = self.create_rounded_rectangle(canvas, 2, 2, 238, 78, 20, 
                                                fill=self.colors["primary"], 
                                                outline=self.colors["dark_border"], width=2)
        
        # Add text with emoji
        text_id = canvas.create_text(120, 40, text=f"{emoji} {text}", 
                                   font=("Segoe UI", 18, "bold"), 
                                   fill=self.colors["text_light"])
        
        # Bind events
        def on_enter(e):
            canvas.itemconfig(button_id, fill=self.colors["primary_dark"])
        
        def on_leave(e):
            canvas.itemconfig(button_id, fill=self.colors["primary"])
        
        def on_click(e):
            command()
        
        canvas.tag_bind(button_id, "<Enter>", on_enter)
        canvas.tag_bind(button_id, "<Leave>", on_leave)
        canvas.tag_bind(button_id, "<Button-1>", on_click)
        canvas.tag_bind(text_id, "<Enter>", on_enter)
        canvas.tag_bind(text_id, "<Leave>", on_leave)
        canvas.tag_bind(text_id, "<Button-1>", on_click)
        
        return button_frame
    
    def clear_frame(self):
        if self.current_frame:
            self.current_frame.destroy()
    
    def update_score_display(self):
        for game, labels in self.score_labels.items():
            labels.config(text=f"{game}: P1-{self.scores[game]['Player 1']} : P2-{self.scores[game]['Player 2']}")
    
    def record_winner(self, game_name, winner):
        if winner == "Player 1":
            self.scores[game_name]["Player 1"] += 1
        elif winner == "Player 2":
            self.scores[game_name]["Player 2"] += 1
        self.update_score_display()
    
    def show_game_mode_dialog(self, game_name, start_game_callback):
        """Show a dialog to choose between PvP and PvE with difficulty"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Game Mode")
        dialog.geometry("600x600")
        dialog.configure(bg=self.colors["background"])
        dialog.transient(self.root)
        dialog.grab_set()
        dialog.resizable(True, True)

        tk.Label(dialog, text=f"{game_name}", 
                 font=("Segoe UI", 20, "bold"), fg=self.colors["primary"],
                 bg=self.colors["background"]).pack(pady=20)

        tk.Label(dialog, text="Choose Game Mode", 
                 font=("Segoe UI", 14), fg=self.colors["text"],
                 bg=self.colors["background"]).pack(pady=10)

        # PvP Button
        pvp_btn = self.create_rounded_button(dialog, "👤 VS", 
                                            self.colors["primary"], self.colors["text_light"],
                                            self.colors["primary_dark"], 14,
                                            lambda: self.on_mode_selected(dialog, game_name, start_game_callback, "pvp"))
        pvp_btn.pack(pady=10)

        # PvE Buttons
        for diff, color in [("Easy", self.colors["success"]), 
                            ("Medium", self.colors["warning"]), 
                            ("Hard", self.colors["danger"])]:
            btn = self.create_rounded_button(dialog, f"🤖 {diff}", 
                                            color, self.colors["text_light"],
                                            self.colors["primary_dark"], 14,
                                            lambda d=diff: self.on_mode_selected(dialog, game_name, start_game_callback, "pve", d))
            btn.pack(pady=5)
        
        # Back button
        back_btn = self.create_rounded_button(dialog, "⬅️ Back", 
                                             self.colors["background"], self.colors["text"],
                                             self.colors["border"], 14,
                                             dialog.destroy)
        back_btn.pack(pady=10)

    def on_mode_selected(self, dialog, game_name, start_callback, mode, difficulty="Easy"):
        dialog.destroy()
        start_callback(mode, difficulty)

    def start_tic_tac_toe(self):
        self.show_game_mode_dialog("Tic-Tac-Toe", self.confirm_tic_tac_toe)

    def start_checkers(self):
        self.show_game_mode_dialog("Checkers", self.confirm_checkers)

    def start_connect_four(self):
        self.show_game_mode_dialog("Connect Four", self.confirm_connect_four)

    def start_chess(self):
        self.show_game_mode_dialog("Chess", self.confirm_chess)

    def confirm_tic_tac_toe(self, mode, difficulty):
        self.clear_frame()
        TicTacToeGame(self.root, self, mode=mode, difficulty=difficulty)

    def confirm_checkers(self, mode, difficulty):
        self.clear_frame()
        CheckersGame(self.root, self, mode=mode, difficulty=difficulty)

    def confirm_connect_four(self, mode, difficulty):
        self.clear_frame()
        ConnectFourGame(self.root, self, mode=mode, difficulty=difficulty)

    def confirm_chess(self, mode, difficulty):
        self.clear_frame()
        ChessGame(self.root, self, mode=mode, difficulty=difficulty)


class TicTacToeGame:
    def __init__(self, root, app, mode="pvp", difficulty="Easy"):
        self.root = root
        self.app = app
        self.mode = mode
        self.difficulty = difficulty
        self.current_player = "X"
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.game_name = "Tic-Tac-Toe"
        
        self.create_board()
        
        if self.mode == "pve" and self.current_player == "O":
            self.root.after(500, self.ai_move)

    def create_board(self):
        self.frame = tk.Frame(self.root, bg=self.app.colors["background"])
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)
        
        # Title
        title_label = tk.Label(self.frame, text="Tic-Tac-Toe", 
                              font=("Segoe UI", 28, "bold"), fg=self.app.colors["primary"],
                              bg=self.app.colors["background"])
        title_label.pack(pady=(20, 10))
        
        subtitle_label = tk.Label(self.frame, 
                                 text="X marks the spot, O closes the gap!", 
                                 font=("Segoe UI", 14), fg=self.app.colors["text"],
                                 bg=self.app.colors["background"])
        subtitle_label.pack(pady=(0, 20))
        
        # Current player indicator
        self.player_label = tk.Label(self.frame, 
                                    text=f"Current Player: {self.current_player}",
                                    font=("Segoe UI", 16, "bold"), 
                                    fg=self.app.colors["primary"],
                                    bg=self.app.colors["background"])
        self.player_label.pack(pady=10)
        
        # Game board
        self.buttons = []
        board_frame = tk.Frame(self.frame, bg=self.app.colors["background"])
        board_frame.pack()
        
        for i in range(3):
            row = []
            for j in range(3):
                btn_frame = tk.Frame(board_frame, width=80, height=80, 
                                   bg=self.app.colors["background"])
                btn_frame.grid(row=i, column=j, padx=5, pady=5)
                btn_frame.grid_propagate(False)
                
                canvas = tk.Canvas(btn_frame, width=80, height=80, 
                                  bg=self.app.colors["background"], highlightthickness=0)
                canvas.pack()
                
                button_id = self.app.create_rounded_rectangle(canvas, 2, 2, 78, 78, 15, 
                                                            fill=self.app.colors["card_bg"], 
                                                            outline=self.app.colors["dark_border"], width=2)
                
                text_id = canvas.create_text(40, 40, text="", 
                                           font=("Segoe UI", 36, "bold"), 
                                           fill=self.app.colors["primary"])
                
                row.append({
                    'frame': btn_frame,
                    'canvas': canvas,
                    'button_id': button_id,
                    'text_id': text_id
                })
                
                def handler(row=i, col=j, c=canvas, t=text_id):
                    def click(e):
                        self.make_move(row, col)
                    return click
                
                canvas.tag_bind(button_id, "<Button-1>", handler(i, j))
                canvas.tag_bind(text_id, "<Button-1>", handler(i, j))
                
            self.buttons.append(row)
        
        # Control buttons
        control_frame = tk.Frame(self.frame, bg=self.app.colors["background"])
        control_frame.pack(pady=30)
        
        restart_btn = self.app.create_rounded_button(control_frame, "🔄 Restart", 
                               self.app.colors["warning"], 
                               self.app.colors["text_light"],
                               "#e8590c", 14, self.restart_game)
        restart_btn.pack(side=tk.LEFT, padx=15)
        
        back_btn = self.app.create_rounded_button(control_frame, "🏠 Back to Menu", 
                            self.app.colors["primary"], 
                            self.app.colors["text_light"],
                            self.app.colors["primary_dark"], 14, self.back_to_menu)
        back_btn.pack(side=tk.LEFT, padx=15)

    def make_move(self, row, col):
        if self.board[row][col] != "":
            return

        self.board[row][col] = self.current_player
        self.buttons[row][col]['canvas'].itemconfig(self.buttons[row][col]['text_id'], 
                                                   text=self.current_player)
        
        if self.check_winner():
            winner = "Player 1" if self.current_player == "X" else "Player 2"
            messagebox.showinfo("🎉 Game Over", f"{winner} wins!")
            self.app.record_winner(self.game_name, winner)
            self.restart_game()
            return
        elif self.is_board_full():
            messagebox.showinfo("🤝 Game Over", "It's a tie!")
            self.restart_game()
            return

        self.current_player = "O" if self.current_player == "X" else "X"
        self.player_label.config(text=f"Current Player: {self.current_player}")

        if self.mode == "pve" and self.current_player == "O":
            self.root.after(500, self.ai_move)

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

    def is_board_full(self):
        return all(cell != "" for row in self.board for cell in row)

    def restart_game(self):
        self.current_player = "X"
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.player_label.config(text=f"Current Player: {self.current_player}")
        for i in range(3):
            for j in range(3):
                self.buttons[i][j]['canvas'].itemconfig(self.buttons[i][j]['text_id'], text="")

    def back_to_menu(self):
        self.frame.destroy()
        self.app.create_main_menu()

    def ai_move(self):
        if self.current_player != "O" or self.mode != "pve":
            return

        if self.difficulty == "Easy":
            move = self.random_move()
        elif self.difficulty == "Medium":
            move = self.blocking_move() or self.random_move()
        else:
            move = self.best_move()

        if move:
            row, col = move
            self.make_move(row, col)

    def random_move(self):
        empty_cells = [(i, j) for i in range(3) for j in range(3) if self.board[i][j] == ""]
        return empty_cells[np.random.choice(len(empty_cells))] if empty_cells else None

    def blocking_move(self):
        for player in ["O", "X"]:
            for i in range(3):
                for j in range(3):
                    if self.board[i][j] == "":
                        self.board[i][j] = player
                        if self.check_winner():
                            self.board[i][j] = ""
                            return (i, j)
                        self.board[i][j] = ""
        return None

    def best_move(self):
        best_score = -float('inf')
        best_move = None
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == "":
                    self.board[i][j] = "O"
                    score = self.minimax(False)
                    self.board[i][j] = ""
                    if score > best_score:
                        best_score = score
                        best_move = (i, j)
        return best_move or self.random_move()

    def minimax(self, is_maximizing):
        if self.check_winner():
            return 1 if not is_maximizing else -1
        if self.is_board_full():
            return 0

        best_score = -float('inf') if is_maximizing else float('inf')
        player = "O" if is_maximizing else "X"
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == "":
                    self.board[i][j] = player
                    score = self.minimax(not is_maximizing)
                    self.board[i][j] = ""
                    if is_maximizing:
                        best_score = max(score, best_score)
                    else:
                        best_score = min(score, best_score)
        return best_score


class CheckersGame:
    def __init__(self, root, app, mode="pvp", difficulty="Easy"):
        self.root = root
        self.app = app
        self.mode = mode
        self.difficulty = difficulty
        self.board_size = 8
        self.cell_size = 60
        self.board = self.create_initial_board()
        self.selected_piece = None
        self.current_player = "red"
        self.game_name = "Checkers"
        
        self.create_board()
        
        if self.mode == "pve" and self.current_player == "black":
            self.root.after(500, self.ai_move)

    def create_initial_board(self):
        board = np.zeros((8, 8), dtype=object)
        for row in range(3):
            for col in range(8):
                if (row + col) % 2 == 1:
                    board[row][col] = "red"
        for row in range(5, 8):
            for col in range(8):
                if (row + col) % 2 == 1:
                    board[row][col] = "black"
        return board

    def create_board(self):
        self.frame = tk.Frame(self.root, bg=self.app.colors["background"])
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)
        
        title_label = tk.Label(self.frame, text="Checkers", 
                              font=("Segoe UI", 28, "bold"), fg=self.app.colors["primary"],
                              bg=self.app.colors["background"])
        title_label.pack(pady=(20, 10))
        
        subtitle_label = tk.Label(self.frame, 
                                 text="Jump to victory!", 
                                 font=("Segoe UI", 14), fg=self.app.colors["text"],
                                 bg=self.app.colors["background"])
        subtitle_label.pack(pady=(0, 20))
        
        self.player_label = tk.Label(self.frame, 
                                    text=f"Current Player: {self.current_player.capitalize()}",
                                    font=("Segoe UI", 16, "bold"), 
                                    fg=self.app.colors["primary"],
                                    bg=self.app.colors["background"])
        self.player_label.pack(pady=10)
        
        self.canvas = tk.Canvas(self.frame, 
                               width=self.board_size*self.cell_size, 
                               height=self.board_size*self.cell_size,
                               bg=self.app.colors["background"],
                               highlightthickness=0)
        self.canvas.pack()
        
        self.draw_board()
        self.bind_clicks()
        
        control_frame = tk.Frame(self.frame, bg=self.app.colors["background"])
        control_frame.pack(pady=30)
        
        restart_btn = self.app.create_rounded_button(control_frame, "🔄 Restart", 
                               self.app.colors["warning"], 
                               self.app.colors["text_light"],
                               "#e8590c", 14, self.restart_game)
        restart_btn.pack(side=tk.LEFT, padx=15)
        
        back_btn = self.app.create_rounded_button(control_frame, "🏠 Back to Menu", 
                            self.app.colors["primary"], 
                            self.app.colors["text_light"],
                            self.app.colors["primary_dark"], 14, self.back_to_menu)
        back_btn.pack(side=tk.LEFT, padx=15)

    def draw_board(self):
        self.canvas.delete("all")
        light_color = "#f0e6d2"
        dark_color = "#b89b73"
        
        for row in range(self.board_size):
            for col in range(self.board_size):
                x1 = col * self.cell_size
                y1 = row * self.cell_size
                x2 = x1 + self.cell_size
                y2 = y1 + self.cell_size
                
                color = light_color if (row + col) % 2 == 0 else dark_color
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="")
                
                if self.board[row][col] != 0:
                    piece_color = "#e74c3c" if self.board[row][col] == "red" else "#34495e"
                    highlight_color = "#c0392b" if self.board[row][col] == "red" else "#2c3e50"
                    self.canvas.create_oval(x1+8, y1+8, x2-8, y2-8, 
                                          fill=piece_color, outline=highlight_color, width=3)
                    
                    if self.selected_piece and self.selected_piece == (row, col):
                        self.canvas.create_oval(x1+5, y1+5, x2-5, y2-5, 
                                              outline="#f1c40f", width=4)

    def bind_clicks(self):
        self.canvas.bind("<Button-1>", self.handle_click)

    def handle_click(self, event):
        if self.mode == "pve" and self.current_player == "black":
            return

        col = event.x // self.cell_size
        row = event.y // self.cell_size

        if self.selected_piece is None:
            if self.board[row][col] != 0 and self.board[row][col] == self.current_player:
                self.selected_piece = (row, col)
                self.draw_board()
        else:
            old_row, old_col = self.selected_piece
            if self.is_valid_move(old_row, old_col, row, col):
                self.board[row][col] = self.board[old_row][old_col]
                self.board[old_row][old_col] = 0
                if abs(row - old_row) == 2:
                    jumped_row = (row + old_row) // 2
                    jumped_col = (col + old_col) // 2
                    self.board[jumped_row][jumped_col] = 0

                if self.check_winner():
                    winner = "Player 1" if self.current_player == "red" else "Player 2"
                    messagebox.showinfo("🎉 Game Over", f"{winner} wins!")
                    self.app.record_winner(self.game_name, winner)
                    self.restart_game()
                    return

                self.current_player = "black" if self.current_player == "red" else "red"
                self.player_label.config(text=f"Current Player: {self.current_player.capitalize()}")

                if self.mode == "pve" and self.current_player == "black":
                    self.root.after(500, self.ai_move)

            self.selected_piece = None
            self.draw_board()

    def is_valid_move(self, from_row, from_col, to_row, to_col):
        if not (0 <= to_row < 8 and 0 <= to_col < 8) or self.board[to_row][to_col] != 0:
            return False
        if self.board[from_row][from_col] != self.current_player:
            return False
        if (from_row + from_col) % 2 == 0 or (to_row + to_col) % 2 == 0:
            return False

        row_diff = to_row - from_row
        col_diff = abs(to_col - from_col)
        if self.current_player == "red":
            if row_diff == 1 and col_diff == 1:
                return True
            elif row_diff == 2 and col_diff == 2:
                jumped_row = from_row + 1
                jumped_col = (from_col + to_col) // 2
                return self.board[jumped_row][jumped_col] == "black"
        else:
            if row_diff == -1 and col_diff == 1:
                return True
            elif row_diff == -2 and col_diff == 2:
                jumped_row = from_row - 1
                jumped_col = (from_col + to_col) // 2
                return self.board[jumped_row][jumped_col] == "red"
        return False

    def check_winner(self):
        opponent = "black" if self.current_player == "red" else "red"
        for row in range(8):
            for col in range(8):
                if self.board[row][col] == opponent and self.can_piece_move(row, col):
                    return False
        return True

    def can_piece_move(self, row, col):
        player = self.board[row][col]
        directions = [(1, -1), (1, 1)] if player == "red" else [(-1, -1), (-1, 1)]
        for d_row, d_col in directions:
            new_row, new_col = row + d_row, col + d_col
            if (0 <= new_row < 8 and 0 <= new_col < 8 and 
                self.board[new_row][new_col] == 0 and (new_row + new_col) % 2 == 1):
                return True
            new_row, new_col = row + 2*d_row, col + 2*d_col
            jumped_row, jumped_col = row + d_row, col + d_col
            if (0 <= new_row < 8 and 0 <= new_col < 8 and 
                self.board[new_row][new_col] == 0 and 
                self.board[jumped_row][jumped_col] == ("black" if player == "red" else "red") and
                (new_row + new_col) % 2 == 1):
                return True
        return False

    def ai_move(self):
        if self.current_player != "black" or self.mode != "pve":
            return
        valid_moves = self.get_all_valid_moves("black")
        if not valid_moves:
            messagebox.showinfo("🎉 Game Over", "Player 1 wins!")
            self.app.record_winner(self.game_name, "Player 1")
            self.restart_game()
            return

        if self.difficulty == "Easy":
            move = random.choice(valid_moves)
        elif self.difficulty == "Medium":
            captures = [m for m in valid_moves if abs(m[0] - m[2]) == 2]
            move = random.choice(captures) if captures else random.choice(valid_moves)
        else:
            best_move = None
            best_score = -float('inf')
            for m in valid_moves:
                score = 10 if abs(m[0] - m[2]) == 2 else 0
                score += (7 - m[2])
                if 3 <= m[3] <= 4:
                    score += 5
                if score > best_score:
                    best_score = score
                    best_move = m
            move = best_move

        from_row, from_col, to_row, to_col = move
        self.board[to_row][to_col] = "black"
        self.board[from_row][from_col] = 0
        if abs(to_row - from_row) == 2:
            self.board[(from_row + to_row) // 2][(from_col + to_col) // 2] = 0

        if self.check_winner():
            messagebox.showinfo("🎉 Game Over", "Player 2 wins!")
            self.app.record_winner(self.game_name, "Player 2")
            self.restart_game()
            return

        self.current_player = "red"
        self.player_label.config(text=f"Current Player: {self.current_player.capitalize()}")
        self.draw_board()

    def get_all_valid_moves(self, player):
        moves = []
        for row in range(8):
            for col in range(8):
                if self.board[row][col] == player:
                    for d_row, d_col in [(1, -1), (1, 1), (-1, -1), (-1, 1)]:
                        new_row, new_col = row + d_row, col + d_col
                        if (0 <= new_row < 8 and 0 <= new_col < 8 and 
                            self.board[new_row][new_col] == 0 and (new_row + new_col) % 2 == 1):
                            moves.append((row, col, new_row, new_col))
                        new_row, new_col = row + 2*d_row, col + 2*d_col
                        jumped_row, jumped_col = row + d_row, col + d_col
                        if (0 <= new_row < 8 and 0 <= new_col < 8 and 
                            self.board[new_row][new_col] == 0 and 
                            self.board[jumped_row][jumped_col] == ("red" if player == "black" else "black") and
                            (new_row + new_col) % 2 == 1):
                            moves.append((row, col, new_row, new_col))
        return moves

    def restart_game(self):
        self.board = self.create_initial_board()
        self.selected_piece = None
        self.current_player = "red"
        self.player_label.config(text=f"Current Player: {self.current_player.capitalize()}")
        self.draw_board()

    def back_to_menu(self):
        self.frame.destroy()
        self.app.create_main_menu()


class ConnectFourGame:
    def __init__(self, root, app, mode="pvp", difficulty="Easy"):
        self.root = root
        self.app = app
        self.mode = mode
        self.difficulty = difficulty
        self.rows = 6
        self.cols = 7
        self.board = np.zeros((self.rows, self.cols), dtype=int)
        self.current_player = 1
        self.cell_size = 65
        self.game_name = "Connect Four"
        
        self.create_board()
        
        if self.mode == "pve" and self.current_player == 2:
            self.root.after(500, self.ai_move)

    def create_board(self):
        self.frame = tk.Frame(self.root, bg=self.app.colors["background"])
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)
        
        title_label = tk.Label(self.frame, text="Connect Four", 
                              font=("Segoe UI", 28, "bold"), fg=self.app.colors["primary"],
                              bg=self.app.colors["background"])
        title_label.pack(pady=(20, 10))
        
        subtitle_label = tk.Label(self.frame, 
                                 text="Connect four in a row to win!", 
                                 font=("Segoe UI", 14), fg=self.app.colors["text"],
                                 bg=self.app.colors["background"])
        subtitle_label.pack(pady=(0, 20))
        
        self.player_label = tk.Label(self.frame, 
                                    text=f"Current Player: {self.current_player}",
                                    font=("Segoe UI", 16, "bold"), 
                                    fg=self.app.colors["primary"],
                                    bg=self.app.colors["background"])
        self.player_label.pack(pady=10)
        
        self.canvas = tk.Canvas(self.frame, 
                               width=self.cols*self.cell_size, 
                               height=self.rows*self.cell_size + 80,
                               bg=self.app.colors["background"],
                               highlightthickness=0)
        self.canvas.pack()
        
        self.draw_board()
        self.bind_columns()
        
        control_frame = tk.Frame(self.frame, bg=self.app.colors["background"])
        control_frame.pack(pady=30)
        
        restart_btn = self.app.create_rounded_button(control_frame, "🔄 Restart", 
                               self.app.colors["warning"], 
                               self.app.colors["text_light"],
                               "#e8590c", 14, self.restart_game)
        restart_btn.pack(side=tk.LEFT, padx=15)
        
        back_btn = self.app.create_rounded_button(control_frame, "🏠 Back to Menu", 
                            self.app.colors["primary"], 
                            self.app.colors["text_light"],
                            self.app.colors["primary_dark"], 14, self.back_to_menu)
        back_btn.pack(side=tk.LEFT, padx=15)

    def draw_board(self):
        self.canvas.delete("all")
        board_bg = "#2c5aa0"
        self.canvas.create_rectangle(10, 10, self.cols*self.cell_size-10, 
                                   self.rows*self.cell_size-10, 
                                   fill=board_bg, outline=board_bg, width=3, stipple="gray25")
        
        for row in range(self.rows):
            for col in range(self.cols):
                x1 = col * self.cell_size + 15
                y1 = row * self.cell_size + 15
                x2 = x1 + self.cell_size - 30
                y2 = y1 + self.cell_size - 30
                self.canvas.create_oval(x1+2, y1+2, x2+2, y2+2, fill="#3a7bd5", outline="")
                self.canvas.create_oval(x1, y1, x2, y2, fill="#e8f4fc", outline="#b8d9f0", width=2)
                if self.board[row][col] == 1:
                    self.canvas.create_oval(x1+5, y1+5, x2-5, y2-5, 
                                          fill="#ef5a5a", outline="#c74747", width=3)
                elif self.board[row][col] == 2:
                    self.canvas.create_oval(x1+5, y1+5, x2-5, y2-5, 
                                          fill="#2e3cff", outline="#1726fc", width=3)
        
        for col in range(self.cols):
            x = col * self.cell_size + self.cell_size // 2
            y = self.rows * self.cell_size + 45
            self.canvas.create_text(x, y, text=f"Drop", font=("Segoe UI", 13, "bold"), 
                                  fill=self.app.colors["primary"])
            self.canvas.create_rectangle(col * self.cell_size + 10, 
                                       self.rows * self.cell_size + 25,
                                       col * self.cell_size + self.cell_size - 10,
                                       self.rows * self.cell_size + 65,
                                       outline="#000000", width=1, stipple="gray25")

    def bind_columns(self):
        self.canvas.bind("<Button-1>", self.handle_click)

    def handle_click(self, event):
        if self.current_player != 1:
            return
        col = event.x // self.cell_size
        if (event.y < self.rows * self.cell_size or event.y > self.rows * self.cell_size + 65) or col < 0 or col >= self.cols or self.board[0][col] != 0:
            return
        row = self.get_next_row(col)
        self.board[row][col] = 1
        self.draw_board()
        if self.check_winner():
            messagebox.showinfo("🎉 Game Over", "Player 1 wins!")
            self.app.record_winner(self.game_name, "Player 1")
            self.restart_game()
            return
        if self.is_board_full():
            messagebox.showinfo("🤝 Game Over", "It's a tie!")
            self.restart_game()
            return
        self.current_player = 2
        self.player_label.config(text=f"Current Player: {self.current_player}")
        if self.mode == "pve":
            self.root.after(500, self.ai_move)

    def get_next_row(self, col):
        for r in range(self.rows - 1, -1, -1):
            if self.board[r][col] == 0:
                return r
        return -1

    def check_winner(self):
        for row in range(self.rows):
            for col in range(self.cols - 3):
                if all(self.board[row][col + i] == self.current_player for i in range(4)):
                    return True
        for row in range(self.rows - 3):
            for col in range(self.cols):
                if all(self.board[row + i][col] == self.current_player for i in range(4)):
                    return True
        for row in range(self.rows - 3):
            for col in range(self.cols - 3):
                if all(self.board[row + i][col + i] == self.current_player for i in range(4)):
                    return True
        for row in range(3, self.rows):
            for col in range(self.cols - 3):
                if all(self.board[row - i][col + i] == self.current_player for i in range(4)):
                    return True
        return False

    def is_board_full(self):
        return all(self.board[0][col] != 0 for col in range(self.cols))

    def ai_move(self):
        if self.current_player != 2 or self.mode != "pve":
            return
        if self.difficulty == "Easy":
            col = self.random_move()
        elif self.difficulty == "Medium":
            col = self.smart_move()
        else:
            col = self.best_move_c4()
        if col is not None and self.board[0][col] == 0:
            row = self.get_next_row(col)
            self.board[row][col] = 2
            self.draw_board()
            if self.check_winner():
                messagebox.showinfo("🎉 Game Over", "Player 2 wins!")
                self.app.record_winner(self.game_name, "Player 2")
                self.restart_game()
                return
            if self.is_board_full():
                messagebox.showinfo("🤝 Game Over", "It's a tie!")
                self.restart_game()
                return
            self.current_player = 1
            self.player_label.config(text=f"Current Player: {self.current_player}")

    def random_move(self):
        valid_cols = [c for c in range(self.cols) if self.board[0][c] == 0]
        return random.choice(valid_cols) if valid_cols else None

    def smart_move(self):
        for player in [2, 1]:
            for col in range(self.cols):
                if self.board[0][col] != 0:
                    continue
                row = self.get_next_row(col)
                self.board[row][col] = player
                if self.check_winner():
                    self.board[row][col] = 0
                    return col
                self.board[row][col] = 0
        return self.random_move()

    def best_move_c4(self):
        _, col = self.minimax_c4(5, True, -float('inf'), float('inf'))
        return col if col is not None else self.random_move()

    def minimax_c4(self, depth, maximizing, alpha, beta):
        if self.check_winner():
            return (1 if self.current_player == 2 else -1, None)
        if depth == 0 or self.is_board_full():
            return (self.evaluate_board(), None)
        valid_cols = [c for c in range(self.cols) if self.board[0][c] == 0]
        if maximizing:
            max_eval = -float('inf')
            best_col = random.choice(valid_cols) if valid_cols else None
            for col in valid_cols:
                row = self.get_next_row(col)
                self.board[row][col] = 2
                eval_score, _ = self.minimax_c4(depth - 1, False, alpha, beta)
                self.board[row][col] = 0
                if eval_score > max_eval:
                    max_eval = eval_score
                    best_col = col
                alpha = max(alpha, eval_score)
                if beta <= alpha:
                    break
            return max_eval, best_col
        else:
            min_eval = float('inf')
            best_col = None
            for col in valid_cols:
                row = self.get_next_row(col)
                self.board[row][col] = 1
                eval_score, _ = self.minimax_c4(depth - 1, True, alpha, beta)
                self.board[row][col] = 0
                if eval_score < min_eval:
                    min_eval = eval_score
                    best_col = col
                beta = min(beta, eval_score)
                if beta <= alpha:
                    break
            return min_eval, best_col

    def evaluate_board(self):
        score = 0
        center_array = self.board[:, 3]
        score += np.count_nonzero(center_array == 2) * 3
        return score

    def restart_game(self):
        self.board = np.zeros((self.rows, self.cols), dtype=int)
        self.current_player = 1
        self.player_label.config(text=f"Current Player: {self.current_player}")
        self.draw_board()

    def back_to_menu(self):
        self.frame.destroy()
        self.app.create_main_menu()


class ChessGame:
    def __init__(self, root, app, mode="pvp", difficulty="Easy"):
        self.root = root
        self.app = app
        self.mode = mode
        self.difficulty = difficulty
        self.board_size = 8
        self.cell_size = 60
        self.board = self.create_initial_board()
        self.selected_piece = None
        self.current_player = "white"
        self.game_name = "Chess"
        
        self.create_board()
        
        if self.mode == "pve" and self.current_player == "black":
            self.root.after(500, self.ai_move)

    def create_initial_board(self):
        board = np.full((8, 8), "", dtype=object)
        for col in range(8):
            board[1][col] = "bp"
            board[6][col] = "wp"
        board[0][0] = "br"; board[0][7] = "br"
        board[7][0] = "wr"; board[7][7] = "wr"
        board[0][1] = "bn"; board[0][6] = "bn"
        board[7][1] = "wn"; board[7][6] = "wn"
        board[0][2] = "bb"; board[0][5] = "bb"
        board[7][2] = "wb"; board[7][5] = "wb"
        board[0][3] = "bq"; board[7][3] = "wq"
        board[0][4] = "bk"; board[7][4] = "wk"
        return board

    def create_board(self):
        self.frame = tk.Frame(self.root, bg=self.app.colors["background"])
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)
        
        title_label = tk.Label(self.frame, text="Chess", 
                              font=("Segoe UI", 28, "bold"), fg=self.app.colors["primary"],
                              bg=self.app.colors["background"])
        title_label.pack(pady=(20, 10))
        
        subtitle_label = tk.Label(self.frame, 
                                 text="Think ahead, plan your strategy!", 
                                 font=("Segoe UI", 14), fg=self.app.colors["text"],
                                 bg=self.app.colors["background"])
        subtitle_label.pack(pady=(0, 20))
        
        self.player_label = tk.Label(self.frame, 
                                    text=f"Current Player: {self.current_player.capitalize()}",
                                    font=("Segoe UI", 16, "bold"), 
                                    fg=self.app.colors["primary"],
                                    bg=self.app.colors["background"])
        self.player_label.pack(pady=10)
        
        self.canvas = tk.Canvas(self.frame, 
                               width=self.board_size*self.cell_size, 
                               height=self.board_size*self.cell_size,
                               bg=self.app.colors["background"],
                               highlightthickness=0)
        self.canvas.pack()
        
        self.draw_board()
        self.bind_clicks()
        
        control_frame = tk.Frame(self.frame, bg=self.app.colors["background"])
        control_frame.pack(pady=30)
        
        restart_btn = self.app.create_rounded_button(control_frame, "🔄 Restart", 
                               self.app.colors["warning"], 
                               self.app.colors["text_light"],
                               "#e8590c", 14, self.restart_game)
        restart_btn.pack(side=tk.LEFT, padx=15)
        
        back_btn = self.app.create_rounded_button(control_frame, "🏠 Back to Menu", 
                            self.app.colors["primary"], 
                            self.app.colors["text_light"],
                            self.app.colors["primary_dark"], 14, self.back_to_menu)
        back_btn.pack(side=tk.LEFT, padx=15)

    def draw_board(self):
        self.canvas.delete("all")
        light_color = "#f8eee8"
        dark_color = "#b58c75"
        for row in range(self.board_size):
            for col in range(self.board_size):
                x1 = col * self.cell_size
                y1 = row * self.cell_size
                x2 = x1 + self.cell_size
                y2 = y1 + self.cell_size
                color = light_color if (row + col) % 2 == 0 else dark_color
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="")
                piece = self.board[row][col]
                if piece != "":
                    self.draw_piece(row, col, piece)
                if self.selected_piece and self.selected_piece == (row, col):
                    self.canvas.create_rectangle(x1, y1, x2, y2, outline="#fcf119", width=5)

    def draw_piece(self, row, col, piece):
        x = col * self.cell_size + self.cell_size // 2
        y = row * self.cell_size + self.cell_size // 2
        piece_type = piece[1].upper()
        is_white = piece[0] == "w"
        symbols = {"P": "♙", "R": "♖", "N": "♘", "B": "♗", "Q": "♕", "K": "♔"}
        bg_color = "#ffffff" if is_white else "#000000"
        text_color = "#000000" if is_white else "#ffffff"
        outline_color = "#000000"
        radius = self.cell_size // 3
        self.canvas.create_oval(x-(radius+3), y-(radius+5), x+(radius+3), y+(radius+5), 
                              fill=bg_color, outline=outline_color, width=2)
        self.canvas.create_text(x, y-5, text=symbols[piece_type], fill=text_color, 
                              font=("Segoe UI Symbol", 28))
        self.canvas.create_text(x, y+16, text=piece_type, fill=text_color, 
                              font=("Segoe UI", 11, "bold"))

    def bind_clicks(self):
        self.canvas.bind("<Button-1>", self.handle_click)

    def handle_click(self, event):
        if self.mode == "pve" and self.current_player == "black":
            return
        col = event.x // self.cell_size
        row = event.y // self.cell_size
        if self.selected_piece is None:
            piece = self.board[row][col]
            if piece != "" and piece[0] == ("w" if self.current_player == "white" else "b"):
                self.selected_piece = (row, col)
                self.draw_board()
        else:
            old_row, old_col = self.selected_piece
            if self.is_valid_move(old_row, old_col, row, col):
                self.board[row][col] = self.board[old_row][old_col]
                self.board[old_row][old_col] = ""
                if self.check_winner():
                    winner = "Player 1" if self.current_player == "white" else "Player 2"
                    messagebox.showinfo("🎉 Game Over", f"{winner} wins by capturing the king!")
                    self.app.record_winner(self.game_name, winner)
                    self.restart_game()
                    return
                self.current_player = "black" if self.current_player == "white" else "white"
                self.player_label.config(text=f"Current Player: {self.current_player.capitalize()}")
                if self.mode == "pve" and self.current_player == "black":
                    self.root.after(500, self.ai_move)
            self.selected_piece = None
            self.draw_board()

    def is_valid_move(self, from_row, from_col, to_row, to_col):
        if not (0 <= to_row < 8 and 0 <= to_col < 8):
            return False
        piece = self.board[from_row][from_col]
        if piece == "":
            return False
        target_piece = self.board[to_row][to_col]
        if target_piece != "" and target_piece[0] == piece[0]:
            return False
        piece_type = piece[1].upper()

        if piece_type == "P":
            direction = -1 if piece[0] == "w" else 1
            if from_col == to_col and target_piece == "":
                if to_row == from_row + direction:
                    return True
                if (from_row == 6 and piece[0] == "w" and to_row == 4 and self.board[5][from_col] == ""):
                    return True
                if (from_row == 1 and piece[0] == "b" and to_row == 3 and self.board[2][from_col] == ""):
                    return True
            if to_row == from_row + direction and abs(to_col - from_col) == 1 and target_piece != "":
                return True
            return False

        if piece_type == "R":
            if from_row != to_row and from_col != to_col:
                return False
            if from_row == to_row:
                step = 1 if to_col > from_col else -1
                for col in range(from_col + step, to_col, step):
                    if self.board[from_row][col] != "":
                        return False
            else:
                step = 1 if to_row > from_row else -1
                for row in range(from_row + step, to_row, step):
                    if self.board[row][from_col] != "":
                        return False
            return True

        if piece_type == "B":
            if abs(to_row - from_row) != abs(to_col - from_col):
                return False
            row_step = 1 if to_row > from_row else -1
            col_step = 1 if to_col > from_col else -1
            row, col = from_row + row_step, from_col + col_step
            while row != to_row and col != to_col:
                if self.board[row][col] != "":
                    return False
                row += row_step
                col += col_step
            return True

        if piece_type == "Q":
            if from_row != to_row and from_col != to_col and abs(to_row - from_row) != abs(to_col - from_col):
                return False
            if from_row == to_row:
                step = 1 if to_col > from_col else -1
                for col in range(from_col + step, to_col, step):
                    if self.board[from_row][col] != "":
                        return False
            elif from_col == to_col:
                step = 1 if to_row > from_row else -1
                for row in range(from_row + step, to_row, step):
                    if self.board[row][from_col] != "":
                        return False
            else:
                row_step = 1 if to_row > from_row else -1
                col_step = 1 if to_col > from_col else -1
                row, col = from_row + row_step, from_col + col_step
                while row != to_row and col != to_col:
                    if self.board[row][col] != "":
                        return False
                    row += row_step
                    col += col_step
            return True

        if piece_type == "K":
            return abs(to_row - from_row) <= 1 and abs(to_col - from_col) <= 1

        if piece_type == "N":
            row_diff = abs(to_row - from_row)
            col_diff = abs(to_col - from_col)
            return (row_diff == 2 and col_diff == 1) or (row_diff == 1 and col_diff == 2)

        return False

    def check_winner(self):
        white_king = black_king = False
        for row in range(8):
            for col in range(8):
                piece = self.board[row][col]
                if piece == "wk":
                    white_king = True
                elif piece == "bk":
                    black_king = True
        return not white_king or not black_king

    def ai_move(self):
        if self.current_player != "black" or self.mode != "pve":
            return
        moves = self.get_all_valid_moves("black")
        if not moves:
            if self.check_winner():
                messagebox.showinfo("🎉 Game Over", "Player 1 wins!")
                self.app.record_winner(self.game_name, "Player 1")
                self.restart_game()
            return
        if self.difficulty == "Easy":
            move = random.choice(moves)
        elif self.difficulty == "Medium":
            captures = [m for m in moves if self.board[m[2]][m[3]] != ""]
            move = random.choice(captures) if captures else random.choice(moves)
        else:
            best_move = None
            best_score = -float('inf')
            for m in moves:
                score = {"p":1, "n":3, "b":3, "r":5, "q":9, "k":1000}.get(self.board[m[2]][m[3]][1], 0) if self.board[m[2]][m[3]] else 0
                score += (7 - m[2])
                if 3 <= m[3] <= 4:
                    score += 5
                if score > best_score:
                    best_score = score
                    best_move = m
            move = best_move
        from_row, from_col, to_row, to_col = move
        self.board[to_row][to_col] = self.board[from_row][from_col]
        self.board[from_row][from_col] = ""
        if self.check_winner():
            messagebox.showinfo("🎉 Game Over", "Player 2 wins!")
            self.app.record_winner(self.game_name, "Player 2")
            self.restart_game()
            return
        self.current_player = "white"
        self.player_label.config(text=f"Current Player: {self.current_player.capitalize()}")
        self.draw_board()

    def get_all_valid_moves(self, color):
        moves = []
        for row in range(8):
            for col in range(8):
                piece = self.board[row][col]
                if piece != "" and piece[0] == ("w" if color == "white" else "b"):
                    for to_row in range(8):
                        for to_col in range(8):
                            if self.is_valid_move(row, col, to_row, to_col):
                                moves.append((row, col, to_row, to_col))
        return moves

    def restart_game(self):
        self.board = self.create_initial_board()
        self.selected_piece = None
        self.current_player = "white"
        self.player_label.config(text=f"Current Player: {self.current_player.capitalize()}")
        self.draw_board()

    def back_to_menu(self):
        self.frame.destroy()
        self.app.create_main_menu()


if __name__ == "__main__":
    root = tk.Tk()
    app = GameApp(root)
    root.mainloop()
