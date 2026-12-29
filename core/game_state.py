from dataclasses import dataclass, field, asdict
from time import time

@dataclass
class BaseState:
    bits: int = 0
    total_bits_click: int = 1
    total_bits_second: int = 1

    bits_click_add: int = 1
    bits_click_multi: int = 1

    bit_click_add_price: int = 10
    bit_click_add_price1: int = 100
    bit_click_multi_price: int = 5000
    bit_click_multi_price1: int = 50000

    bits_second_add: int = 0
    bits_second_multi: int = 1

    bit_second_add_price: int = 10
    bit_second_add_price1: int = 100
    bit_second_multi_price: int = 5000
    bit_second_multi_price1: int = 50000

@dataclass
class QuantumState:
    bits: int = 0
    quantum: bool = False

    quantum_formula: float = 2
    improve_quantum_formula_price: int = 10

    base_bit_click_add: int = 1
    base_bit_click_add_price: int = 1

    base_bit_click_multi: int = 1
    base_bit_click_multi_price: int = 100

    base_bit_second_add: int = 1
    base_bit_second_add_price: int = 1

    base_bit_second_multi: int = 1
    base_bit_second_multi_price: int = 100

    qbit_per_qbit_earned_add: int = 0
    qbit_per_qbit_earned_add_price: int = 20

    qbit_per_qbit_earned_multi: int = 0
    qbit_per_qbit_earned_multi_price: int = 500

    more_upgrades_per_bit_upgrade_add: int = 1
    more_upgrades_per_bit_upgrade_add_price: int = 1000

    more_upgrades_per_bit_upgrade_multi: int = 1
    more_upgrades_per_bit_upgrade_multi_price: int = 1000

@dataclass
class EntangledState:
    bits: int = 0
    entangled: bool = False
    entangled_formula: float = 20
    improve_entangled_formula_price: int = 10

    base_bit_click_add: int = 1
    base_bit_click_add_price: int = 1

    base_bit_click_multi: int = 1
    base_bit_click_multi_price: int = 100

    base_bit_second_add: int = 1
    base_bit_second_add_price: int = 1

    base_bit_second_multi: int = 1
    base_bit_second_multi_price: int = 100

    total_qbits_second: int = 0

    base_quantum_second_add: int = 0
    base_quantum_second_add_price: int = 100

    base_quantum_second_multi: int = 1
    base_quantum_second_multi_price: int = 100

    ebit_per_ebit_earned_add: int = 0
    ebit_per_ebit_earned_add_price: int = 20

    ebit_per_ebit_earned_multi: int = 1
    ebit_per_ebit_earned_multi_price: int = 500

@dataclass
class SuperState:
    bits: int = 0
    super_state: bool = False
    super_formula: int = 200
    improve_super_formla_price: int = 10

@dataclass
class NotResettingState:
    og_save_made: float = field(default_factory=time)
    total_clicks: int = 0
    afk_time: int = 0
    afk_time_price: int = 10

@dataclass
class GameState:
    base: BaseState = field(default_factory=BaseState)
    quantum: QuantumState = field(default_factory=QuantumState)
    entangled: EntangledState = field(default_factory=EntangledState)
    super_state: SuperState = field(default_factory=SuperState)
    not_reseting: NotResettingState = field(default_factory=NotResettingState)
    save_time: float = field(default_factory=time)

def default_game_state() -> GameState:
    return GameState()

def state_to_save_dict(state: GameState) -> dict:
    return asdict(state)