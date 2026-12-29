import tkinter as tk

from core.game_manager import GameManager

class GameLoop:
    def __init__(self, root: tk.Tk, manager: GameManager):
        self.root = root
        self.manager = manager
        self.after_id: str | None = None

    def start(self) -> None:
        if self.after_id is None:
            self.after_id = self.root.after(1000, self.tick)

    def tick(self) -> None:
        self.manager.tick()
        self.after_id = self.root.after(1000, self.tick)

    def stop(self) -> None:
        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None