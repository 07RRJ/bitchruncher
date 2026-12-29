import tkinter as tk
from functools import partial

from core.game_manager import GameManager
from logic.upgrades import UPGRADES_BY_MENU, UpgradeDef
from utils.raw_to_human import number_converter

class UpgradeButtons:
    def __init__(self, parent: tk.Widget, menu_key: str, manager: GameManager):
        self.parent = parent
        self.menu_key = menu_key
        self.manager = manager
        self.buttons: list[tuple[tk.Button, UpgradeDef | None]] = []

        self.build()

    def build(self) -> None:
        upgrades = UPGRADES_BY_MENU[self.menu_key]

        if not upgrades:
            self.build_placeholders()
            return

        for index, upgrade in enumerate(upgrades):
            row = index // 3
            col = index % 3

            button = tk.Button(self.parent)
            button.grid(row = row, column = col, sticky = "nsew")
            button.config(command = partial(self.manager.buy_upgrade, upgrade.key))

            self.buttons.append((button, upgrade))

        self.update()

    def build_placeholders(self) -> None:
        for index in range(9):
            row = index // 3
            col = index % 3

            button = tk.Button(self.parent, text = "temp", state = "disabled",)
            button.grid(row = row, column = col, sticky = "nsew")

            self.buttons.append((button, None))

    def update(self) -> None:
        for button, upgrade in self.buttons:
            if upgrade is None:
                continue

            price = self.manager.get_price(upgrade)
            button.config(text=f"{upgrade.label}\nPrice: {number_converter(price)}")