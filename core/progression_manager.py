from dataclasses import dataclass
from math import log10
from time import time

from logic.calculations import (calc_entangled_bits_available, calc_quantum_bits_available, calc_super_bits_available, calc_total_bits_second, calc_total_qbits_second)
from core.game_state import (BaseState, EntangledState, QuantumState)
from core.game_manager import GameManager

@dataclass
class AfkResult:
    seconds: int = 0
    bits: int = 0
    qbits: int = 0
    cheated: bool = False

class ProgressionManager:
    def __init__(self, manager: GameManager):
        self.manager = manager
        self.state = manager.state

    def apply_afk_gains(self) -> AfkResult:
        elapsed = int(time() - self.state.save_time)

        if elapsed < 0:
            return AfkResult(cheated=True)

        if elapsed == 0:
            return AfkResult()

        self.manager.refresh_totals()

        bits_per_second = calc_total_bits_second(self.state)
        qbits_per_second = calc_total_qbits_second(self.state)

        afk_limit = self.state.not_reseting.afk_time

        if elapsed < afk_limit:
            duration = elapsed
        else:
            duration = afk_limit

        gained_bits = bits_per_second * duration
        gained_qbits = qbits_per_second * duration

        self.state.base.bits += gained_bits
        self.state.quantum.bits += gained_qbits

        self.manager.notify()

        return AfkResult(seconds = elapsed, bits = gained_bits, qbits = gained_qbits)

    def quantum_bits_available(self) -> int:
        return calc_quantum_bits_available(self.state)

    def entangled_bits_available(self) -> int:
        return calc_entangled_bits_available(self.state)

    def super_bits_available(self) -> int:
        return calc_super_bits_available(self.state)

    def refresh_unlocks(self) -> None:
        state = self.state
        bits = max(1, state.base.bits)
        digits = int(log10(bits))

        if digits >= 10:
            state.quantum.quantum = True

        if digits >= 1000:
            state.entangled.entangled = True

        if digits >= 100000:
            state.super_state.super_state = True

    def commit_quantum(self) -> bool:
        available = self.quantum_bits_available()

        if available < 1:
            return False

        quantum = self.state.quantum

        gain = (available * quantum.qbit_per_qbit_earned_add * quantum.qbit_per_qbit_earned_multi)

        quantum.bits += gain

        self.state.base = BaseState()

        self.manager.refresh_totals()
        self.manager.notify()

        return True

    def commit_entanglement(self) -> bool:
        available = self.entangled_bits_available()

        if available < 1:
            return False

        entangled = self.state.entangled

        gain = (available * entangled.ebit_per_ebit_earned_add * entangled.ebit_per_ebit_earned_multi)

        entangled.bits += gain

        self.state.base = BaseState()
        self.state.quantum = QuantumState()

        self.manager.refresh_totals()
        self.manager.notify()

        return True

    def commit_super_state(self) -> bool:
        available = self.super_bits_available()

        if available < 1:
            return False

        self.state.super_state.bits += available

        self.state.base = BaseState()
        self.state.quantum = QuantumState()
        self.state.entangled = EntangledState()

        self.manager.refresh_totals()
        self.manager.notify()

        return True