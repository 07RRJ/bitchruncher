from collections import deque
from time import time
from typing import Callable

from core.game_state import GameState
from logic.calculations import (calc_total_bits_click, calc_total_bits_second, calc_total_qbits_second)
from logic.upgrades import UPGRADES_BY_KEY, UpgradeDef

WarningCallback = Callable[[str, str], None]

class GameManager:
    def __init__(self, state: GameState):
        self.state = state
        self.listeners: list[Callable[[], None]] = []
        self.click_times: deque[float] = deque()
        self.last_autoclick_warning = 0.0
        self.warning_callback: WarningCallback | None = None

    def subscribe(self, callback: Callable[[], None]) -> None:
        if callback not in self.listeners:
            self.listeners.append(callback)

    def unsubscribe(self, callback: Callable[[], None]) -> None:
        if callback in self.listeners:
            self.listeners.remove(callback)

    def notify(self) -> None:
        for callback in list(self.listeners):
            callback()

    def refresh_totals(self) -> None:
        state = self.state
        state.base.total_bits_click = calc_total_bits_click(state)
        state.base.total_bits_second = calc_total_bits_second(state)
        state.entangled.total_qbits_second = calc_total_qbits_second(state)

    def click(self) -> int:
        gained = calc_total_bits_click(self.state)

        self.state.base.bits += gained
        self.state.not_reseting.total_clicks += 1

        self.record_click()
        self.notify()

        return gained

    def record_click(self) -> None:
        now = time()
        self.click_times.append(now)

        while self.click_times and now - self.click_times[0] > 1.0:
            self.click_times.popleft()

        if (len(self.click_times) > 12 and now - self.last_autoclick_warning > 3.0):
            self.last_autoclick_warning = now

            if self.warning_callback is not None:
                self.warning_callback("=_=", "smth sus is going on\nare you using a autoclicker?",)

    def tick(self) -> None:
        self.refresh_totals()

        self.state.base.bits += self.state.base.total_bits_second
        self.state.quantum.bits += self.state.entangled.total_qbits_second

        self.notify()

    def get_price(self, upgrade: UpgradeDef) -> int:
        owner = getattr(self.state, upgrade.currency)

        if hasattr(owner, upgrade.price_attr):
            return getattr(owner, upgrade.price_attr)

        return getattr(self.state.not_reseting, upgrade.price_attr)

    def get_wallet_bits(self, upgrade: UpgradeDef) -> int:
        owner = getattr(self.state, upgrade.currency)
        return owner.bits

    def can_afford(self, upgrade: UpgradeDef) -> bool:
        return self.get_wallet_bits(upgrade) >= self.get_price(upgrade)

    def buy_upgrade(self, key: str) -> bool:
        upgrade = UPGRADES_BY_KEY.get(key)

        if upgrade is None:
            return False

        price = self.get_price(upgrade)
        wallet = getattr(self.state, upgrade.currency)

        if wallet.bits < price:
            return False

        wallet.bits -= price
        upgrade.action(self.state)

        self.refresh_totals()
        self.notify()

        return True