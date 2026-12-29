import tkinter as tk
from tkinter import messagebox

from core.game_manager import GameManager
from core.progression_manager import ProgressionManager
from logic.save_load import load
from ui.app import GameApp

def main() -> None:
    result = load()

    if result.status == "tampered":
        messagebox.showwarning("=_=", result.message)
    elif result.status == "corrupt":
        messagebox.showwarning("=_=", result.message)

    root = tk.Tk()

    manager = GameManager(result.state)
    progression = ProgressionManager(manager)

    GameApp(root, manager, progression)

    root.mainloop()

if __name__ == "__main__":
    main()