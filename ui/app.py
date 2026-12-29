from tkinter import messagebox
import tkinter as tk

from core.progression_manager import AfkResult, ProgressionManager
from utils.raw_to_human import number_converter
from core.game_manager import GameManager
from ui.buttons import UpgradeButtons
from core.game_loop import GameLoop
from logic.save_load import save

class GameApp:
    def __init__(self, root: tk.Tk, manager: GameManager, progression: ProgressionManager):
        self.root = root
        self.manager = manager
        self.progression = progression
        self.state = manager.state

        self.loop = GameLoop(root, manager)
        self._visible = {
            "quantum": self.state.quantum.quantum,
            "entangled": self.state.entangled.entangled,
            "super_state": self.state.super_state.super_state,
        }
        self.afk_after_id: str | None = None

        self.setup_window()
        self.build_layout()
        self.setup_weights()

        self.manager.subscribe(self.refresh)
        self.manager.warning_callback = self.show_warning

        self.apply_afk_result(self.progression.apply_afk_gains())

        self.refresh()
        self.loop.start()

    def setup_window(self) -> None:
        self.root.title("bitchruncher")
        self.root.config(bg="white")

        width = 400
        height = 500

        self.root.minsize(width=width, height=height)
        self.root.geometry(f"{width}x{height}")

        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def build_layout(self) -> None:
        root = self.root

        self.bits_menu = tk.Frame(bg="white")
        self.bits_menu.grid(row = 0, rowspan = 2, column = 0, columnspan = 3)

        self.stat_menu = tk.Frame(bg="white")
        self.stat_menu.grid(row = 0, rowspan = 2, column = 2, sticky = "ne")

        self.display_menues = tk.Frame()
        self.display_menues.grid(row = 3, column = 0, columnspan = 3, sticky = "nsew")

        self.base_menu = tk.Frame()
        self.base_menu.grid(row = 4, rowspan = 3, column = 0, columnspan = 3, sticky = "nsew")

        self.quantum_menu = tk.Frame()
        self.quantum_menu.grid(row = 4, rowspan = 3, column = 0, columnspan = 3, sticky = "nsew")
        self.quantum_menu.grid_remove()

        self.entangled_menu = tk.Frame()
        self.entangled_menu.grid(row = 4, rowspan = 3, column = 0, columnspan = 3, sticky = "nsew")
        self.entangled_menu.grid_remove()

        self.super_state_menu = tk.Frame()
        self.super_state_menu.grid(row = 4, rowspan = 3, column = 0, columnspan = 3, sticky = "nsew")
        self.super_state_menu.grid_remove()

        self.display_bits = tk.Label(self.bits_menu, text = f"bits: {self.state.base.bits}", bg = "white", font = "green")
        self.display_bits.grid(row = 0)

        self.display_qbits = tk.Label(self.bits_menu, text=f"qbits: {self.state.quantum.bits}", bg="white", font="green")
        self.display_qbits.grid(row=1)
        self.display_qbits.grid_remove()

        self.display_ebits = tk.Label(self.bits_menu, text=f"ebits: {self.state.entangled.bits}", bg="white", font="green")
        self.display_ebits.grid(row=2)
        self.display_ebits.grid_remove()

        self.display_ssbits = tk.Label(self.bits_menu, text=f"ssbits: {self.state.super_state.bits}", bg="white", font="green")
        self.display_ssbits.grid(row=3)
        self.display_ssbits.grid_remove()

        self.display_total_clicks = tk.Label(self.stat_menu, text=f"total clicks: {self.state.not_reseting.total_clicks}", bg="white")
        self.display_total_clicks.grid(row=0, column=0, sticky="e")

        self.display_bits_click = tk.Label(
            self.stat_menu,
            text = f"bits/click: {number_converter(self.state.base.total_bits_click)}",
            bg = "white"
        )
        self.display_bits_click.grid(row=1, column=0, sticky="e")

        self.display_bits_second = tk.Label(
            self.stat_menu,
            text = f"bits/second: {number_converter(self.state.base.total_bits_second)}",
            bg="white"
        )
        self.display_bits_second.grid(row=2, column=0, sticky="e")

        self.display_qbits_second = tk.Label(
            self.stat_menu,
            text=f"qbits/second: {number_converter(self.state.entangled.total_qbits_second)}",
            bg="white"
        )
        self.display_qbits_second.grid(row=3, column=0, sticky="e")
        self.display_qbits_second.grid_remove()

        self.show_base_menu_btn = tk.Button(self.display_menues, text="base", state="disabled", bg="lightgray", command=self.show_base_menu)
        self.show_base_menu_btn.grid(row=0, column=0, sticky="nsew")

        self.show_quantum_menu_btn = tk.Button(self.display_menues, text="quantum", command=self.show_quantum_menu)
        self.show_quantum_menu_btn.grid(row=0, column=1, sticky="nsew")
        self.show_quantum_menu_btn.grid_remove()

        self.show_entangled_menu_btn = tk.Button(self.display_menues, text="entangled", command=self.show_entangled_menu)
        self.show_entangled_menu_btn.grid(row=1, column=0, sticky="nsew")
        self.show_entangled_menu_btn.grid_remove()

        self.show_super_state_menu_btn = tk.Button(self.display_menues, text="super state", command=self.show_super_state_menu)
        self.show_super_state_menu_btn.grid(row=1, column=1, sticky="nsew")
        self.show_super_state_menu_btn.grid_remove()

        self.show_quantum_button = tk.Button(
            root,
            text = f"quantum for: {self.progression.quantum_bits_available()} qbits",
            command=self.progression.commit_quantum
        )
        self.show_quantum_button.grid(row = 1, column = 0, columnspan = 2, sticky = "sw")
        self.show_quantum_button.grid_remove()

        self.show_entangelment_button = tk.Button(
            root,
            text = f"entangle for: {self.progression.entangled_bits_available()} ebits",
            command = self.progression.commit_entanglement,
        )
        self.show_entangelment_button.grid(row = 1, column = 0, columnspan = 2, sticky = "sw")
        self.show_entangelment_button.grid_remove()

        self.show_super_state_button = tk.Button(
            root,
            text = f"super state for: {self.progression.super_bits_available()} ssbits",
            command = self.progression.commit_super_state
        )
        self.show_super_state_button.grid(row = 1, column = 0, columnspan = 2, sticky = "sw")
        self.show_super_state_button.grid_remove()

        self.upgrade_buttons = {
            "base": UpgradeButtons(self.base_menu, "base", self.manager),
            "quantum": UpgradeButtons(self.quantum_menu, "quantum", self.manager),
            "entangled": UpgradeButtons(self.entangled_menu, "entangled", self.manager),
            "super_state": UpgradeButtons(self.super_state_menu, "super_state", self.manager)
        }

        self.click_button = tk.Button(text="click me biitch", command=self.manager.click)
        self.click_button.grid(row=2, column=0, columnspan=3, sticky="nsew")

        self.save_button = tk.Button(
            text="save",
            command=self.save_game,
        )
        self.save_button.grid(row=0, column=0, sticky="nw")

    def setup_weights(self) -> None:
        root = self.root

        for i in range(7):
            if i != 3:
                root.grid_rowconfigure(i, weight=3, uniform="equal")
            else:
                root.grid_rowconfigure(i, weight=2, uniform="equal")

        for i in range(3):
            root.grid_columnconfigure(i, weight=2, uniform="equal")

            for menu in (
                self.base_menu,
                self.quantum_menu,
                self.entangled_menu,
                self.super_state_menu,
            ):
                menu.grid_rowconfigure(i, weight=2, uniform="equal")
                menu.grid_columnconfigure(i, weight=2, uniform="equal")

        self.display_menues.grid_columnconfigure(
            0,
            weight=1,
            uniform="equal",
        )
        self.display_menues.grid_rowconfigure(
            0,
            weight=1,
            uniform="equal",
        )

        self.bits_menu.grid_rowconfigure(0, weight=1, uniform="equal")
        self.bits_menu.grid_columnconfigure(0, weight=1, uniform="equal")

    def refresh(self) -> None:
        state = self.state

        self.display_bits.config(
            text=f"bits: {number_converter(state.base.bits)}"
        )
        self.display_total_clicks.config(
            text=f"total clicks: {state.not_reseting.total_clicks}"
        )
        self.display_bits_click.config(
            text=(
                "bits/click: "
                f"{number_converter(state.base.total_bits_click)}"
            )
        )
        self.display_bits_second.config(
            text=(
                "bits/second: "
                f"{number_converter(state.base.total_bits_second)}"
            )
        )

        self._sync_stage_visibility()

        if self._visible["quantum"]:
            self.display_qbits.config(
                text=f"qbits: {number_converter(state.quantum.bits)}"
            )
            self.show_quantum_button.config(
                text=(
                    "quantum for: "
                    f"{self.progression.quantum_bits_available()} qbits"
                )
            )

        if self._visible["entangled"]:
            self.display_ebits.config(
                text=f"ebits: {number_converter(state.entangled.bits)}"
            )
            self.display_qbits_second.config(
                text=(
                    "qbits/second: "
                    f"{number_converter(state.entangled.total_qbits_second)}"
                )
            )
            self.show_entangelment_button.config(
                text=(
                    "entangle for: "
                    f"{self.progression.entangled_bits_available()} ebits"
                )
            )

        if self._visible["super_state"]:
            self.display_ssbits.config(
                text=(
                    "ssbits: "
                    f"{number_converter(state.super_state.bits)}"
                )
            )
            self.show_super_state_button.config(
                text=(
                    "super state for: "
                    f"{self.progression.super_bits_available()} ssbits"
                )
            )

        for panel in self.upgrade_buttons.values():
            panel.update()

    def _sync_stage_visibility(self) -> None:
        state = self.state

        if state.quantum.quantum:
            self._visible["quantum"] = True

        if state.entangled.entangled:
            self._visible["entangled"] = True

        if state.super_state.super_state:
            self._visible["super_state"] = True

        if self._visible["quantum"]:
            self.display_qbits.grid()
            self.show_quantum_menu_btn.grid()
            self.display_menues.grid_columnconfigure(
                1,
                weight=1,
                uniform="equal",
            )

        if self._visible["entangled"]:
            self.display_ebits.grid()
            self.display_qbits_second.grid()
            self.show_entangled_menu_btn.grid(columnspan=2)
            self.display_menues.grid_rowconfigure(
                1,
                weight=1,
                uniform="equal",
            )

        if self._visible["super_state"]:
            self.display_ssbits.grid()
            self.show_super_state_menu_btn.grid()
            self.show_entangled_menu_btn.grid(columnspan=1)

    def show_base_menu(self) -> None:
        self.show_base_menu_btn.config(state="disabled", bg="lightgray")
        self.show_quantum_menu_btn.config(
            state="normal",
            bg="SystemButtonFace",
        )
        self.show_entangled_menu_btn.config(
            state="normal",
            bg="SystemButtonFace",
        )
        self.show_super_state_menu_btn.config(
            state="normal",
            bg="SystemButtonFace",
        )

        self.base_menu.grid()
        self.quantum_menu.grid_remove()
        self.entangled_menu.grid_remove()
        self.super_state_menu.grid_remove()

        self.show_quantum_button.grid_remove()
        self.show_entangelment_button.grid_remove()
        self.show_super_state_button.grid_remove()

    def show_quantum_menu(self) -> None:
        self.show_base_menu_btn.config(state="normal", bg="SystemButtonFace")
        self.show_quantum_menu_btn.config(state="disabled", bg="lightgray")
        self.show_entangled_menu_btn.config(
            state="normal",
            bg="SystemButtonFace",
        )
        self.show_super_state_menu_btn.config(
            state="normal",
            bg="SystemButtonFace",
        )

        self.base_menu.grid_remove()
        self.quantum_menu.grid()
        self.entangled_menu.grid_remove()
        self.super_state_menu.grid_remove()

        self.show_quantum_button.grid()
        self.show_entangelment_button.grid_remove()
        self.show_super_state_button.grid_remove()

    def show_entangled_menu(self) -> None:
        self.show_base_menu_btn.config(state="normal", bg="SystemButtonFace")
        self.show_quantum_menu_btn.config(
            state="normal",
            bg="SystemButtonFace",
        )
        self.show_entangled_menu_btn.config(
            state="disabled",
            bg="lightgray",
        )
        self.show_super_state_menu_btn.config(
            state="normal",
            bg="SystemButtonFace",
        )

        self.base_menu.grid_remove()
        self.quantum_menu.grid_remove()
        self.entangled_menu.grid()
        self.super_state_menu.grid_remove()

        self.show_quantum_button.grid_remove()
        self.show_entangelment_button.grid()
        self.show_super_state_button.grid_remove()

    def show_super_state_menu(self) -> None:
        self.show_base_menu_btn.config(state="normal", bg="SystemButtonFace")
        self.show_quantum_menu_btn.config(
            state="normal",
            bg="SystemButtonFace",
        )
        self.show_entangled_menu_btn.config(
            state="normal",
            bg="SystemButtonFace",
        )
        self.show_super_state_menu_btn.config(
            state="disabled",
            bg="lightgray",
        )

        self.base_menu.grid_remove()
        self.quantum_menu.grid_remove()
        self.entangled_menu.grid_remove()
        self.super_state_menu.grid()

        self.show_quantum_button.grid_remove()
        self.show_entangelment_button.grid_remove()
        self.show_super_state_button.grid()

    def save_game(self) -> None:
        if save(self.state):
            messagebox.showinfo("meow", "game saved")
        else:
            messagebox.showwarning("meow", "could not save the game")

    def show_warning(self, title: str, message: str) -> None:
        messagebox.showwarning(title, message)

    def apply_afk_result(self, result: AfkResult) -> None:
        if result.cheated:
            messagebox.showwarning(
                "=_=",
                "are you playing with the pc time to cheat....\n"
                "seriusly.... this is a game i spent time doing\n"
                "just for the fuucks sace\n"
                "its not serius so just play it legit\n"
                "ik its ass..... but tell me that instead of this....",
            )
            save(self.state)
            return

        if result.seconds <= 0:
            return

        afk_message = (
            f"you were afk: {result.seconds // 60} min"
            "\nyou earned:"
            f"\nbits: {number_converter(result.bits)}"
        )
        if result.qbits:
            afk_message += (f"\nqbits: {number_converter(result.qbits)}")

        self.afk_after_id = self.root.after(
            10000,
            lambda: messagebox.showinfo(
                "wb",
                afk_message
            ),
        )

    def on_close(self) -> None:
        self.loop.stop()

        if self.afk_after_id is not None:
            self.root.after_cancel(self.afk_after_id)
            self.afk_after_id = None

        if messagebox.askquestion(
            "meow?",
            "meow meow meow\n"
            "meow meow meow meow\n"
            "meow meow\n"
            "meow wanna save? nyah",
        ) == "yes":
            save(self.state)

        self.root.destroy()