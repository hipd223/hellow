import customtkinter as ctk
from tkinter import messagebox


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Крестики нолики приложение!")
        self.root.geometry("700x920")
        self.root.resizable(False, False)

        self.current_player = "X"
        self.board = [["" for _ in range(3)] for _ in range(3)]

        self.x_score = 0
        self.o_score = 0

        self.x_color = "#4CC9F0"
        self.o_color = "#F72585"

        self.create_ui()

    def create_ui(self):
        # Header
        self.title_label = ctk.CTkLabel(
            self.root,
            text="КРЕСТИКИ НОЛИКИ",
            font=("Montserrat", 38, "bold")
        )
        self.title_label.pack(pady=(25, 10))

        # Current player
        color = self.x_color if self.current_player == "X" else self.o_color

        self.turn_label = ctk.CTkLabel(
            self.root,
            text=f"Ход игрока: {self.current_player}",
            font=("Montserrat", 22, "bold"),
            text_color=color
        )
        
        self.turn_label.pack(pady=10)

        # Score frame
        self.score_frame = ctk.CTkFrame(
            self.root,
            corner_radius=20
        )
        self.score_frame.pack(pady=15, padx=20, fill="x")

        self.x_score_label = ctk.CTkLabel(
            self.score_frame,
            text=f"X : {self.x_score}",
            font=("Montserrat", 24, "bold"),
            text_color="#4CC9F0"
        )
        self.x_score_label.pack(side="left", padx=50, pady=15)

        self.o_score_label = ctk.CTkLabel(
            self.score_frame,
            text=f"O : {self.o_score}",
            font=("Montserrat", 24, "bold"),
            text_color="#F72585"
        )
        self.o_score_label.pack(side="right", padx=50, pady=15)

        # Game board
        self.board_frame = ctk.CTkFrame(
            self.root,
            fg_color="transparent"
        )

        self.board_frame.pack(pady=(25, 25))

        self.buttons = []

        for row in range(3):
            button_row = []
            for col in range(3):
                button = ctk.CTkButton(
                    self.board_frame,
                    text="",
                    width=160,
                    height=160,
                    font=("Montserrat", 52, "bold"),
                    corner_radius=25,
                    fg_color="#1E1E1E",
                    hover_color="#2A2A2A",
                    border_width=3,
                    border_color="#3A3A3A",
                    command=lambda r=row, c=col: self.make_move(r, c)
                )
                button.grid(row=row, column=col, padx=10, pady=10)
                button_row.append(button)
            self.buttons.append(button_row)

        # Bottom frame
        self.bottom_frame = ctk.CTkFrame(
            self.root,
            fg_color="transparent"
        )
        self.bottom_frame.pack(pady=20)

        self.restart_button = ctk.CTkButton(
            self.bottom_frame,
            text="Новая игра",
            width=180,
            height=50,
            corner_radius=16,
            font=("Montserrat", 18, "bold"),
            fg_color="#4361EE",
            hover_color="#3A56D4",
            command=self.reset_board
        )
        self.restart_button.grid(row=0, column=0, padx=10)

        self.theme_button = ctk.CTkButton(
            self.bottom_frame,
            text="Сменить тему",
            width=180,
            height=50,
            corner_radius=16,
            font=("Montserrat", 18, "bold"),
            fg_color="#7209B7",
            hover_color="#5A0890",
            command=self.change_theme
        )
        self.theme_button.grid(row=0, column=1, padx=10)

    def make_move(self, row, col):
        if self.board[row][col] == "":
            self.board[row][col] = self.current_player

            color = "#4CC9F0" if self.current_player == "X" else "#F72585"

            self.buttons[row][col].configure(
                text=self.current_player,
                text_color=color
            )

            if self.check_winner():
                self.show_winner()
                return

            if self.check_draw():
                messagebox.showinfo("Ничья", "Игра закончилась ничьёй!")
                self.reset_board()
                return

            self.current_player = "O" if self.current_player == "X" else "X"
            color = self.x_color if self.current_player == "X" else self.o_color
            self.turn_label.configure(
                text=f"Ход игрока: {self.current_player}",
                text_color=color
            )

    def check_winner(self):
        # Rows
        for row in self.board:
            if row[0] == row[1] == row[2] != "":
                return True

        # Columns
        for col in range(3):
            if (
                self.board[0][col]
                == self.board[1][col]
                == self.board[2][col]
                != ""
            ):
                return True

        # Diagonals
        if (
            self.board[0][0]
            == self.board[1][1]
            == self.board[2][2]
            != ""
        ):
            return True

        if (
            self.board[0][2]
            == self.board[1][1]
            == self.board[2][0]
            != ""
        ):
            return True

        return False

    def check_draw(self):
        for row in self.board:
            for cell in row:
                if cell == "":
                    return False
        return True

    def show_winner(self):
        winner = self.current_player

        if winner == "X":
            self.x_score += 1
        else:
            self.o_score += 1

        self.update_score()

        messagebox.showinfo(
            "Победа",
            f"Игрок {winner} победил!"
        )

        self.reset_board()

    def update_score(self):
        self.x_score_label.configure(text=f"X : {self.x_score}")
        self.o_score_label.configure(text=f"O : {self.o_score}")

    def reset_board(self):
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.current_player = "X"

        self.turn_label.configure(text=f"Ход игрока: {self.current_player}")

        for row in self.buttons:
            for button in row:
                button.configure(text="")

    def change_theme(self):
        current = ctk.get_appearance_mode()

        if current == "Dark":
            ctk.set_appearance_mode("light")
        else:
            ctk.set_appearance_mode("dark")


if __name__ == "__main__":
    root = ctk.CTk()
    app = TicTacToe(root)
    root.mainloop()