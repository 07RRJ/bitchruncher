from dataclasses import dataclass
from math import log10
from typing import Callable

from core.game_state import GameState

def increase_price_base(price: int, multiplier: int = 1) -> int:
    price_increase = max(1, int(log10(price) // 2)) * 2 * multiplier
    return price * price_increase

def increase_price_quantum(price: int, multiplier: int = 1) -> int:
    price_increase = max(1, int(log10(price) // 2)) * 2 * multiplier
    return price * price_increase

def increase_price_entangled(price: int, multiplier: int = 1) -> int:
    price_increase = max(1, int(log10(price) // 2)) * 2 * multiplier
    return price * price_increase

def upgrade_bits_click_add(state: GameState) -> None:
    base = state.base
    quantum = state.quantum

    base.bits_click_add += (1 * quantum.more_upgrades_per_bit_upgrade_add * quantum.more_upgrades_per_bit_upgrade_multi)
    base.bit_click_add_price = increase_price_base(base.bit_click_add_price, 1)

def upgrade_bits_click_add1(state: GameState) -> None:
    base = state.base
    quantum = state.quantum

    base.bits_click_add += (5 * quantum.more_upgrades_per_bit_upgrade_add * quantum.more_upgrades_per_bit_upgrade_multi)
    base.bit_click_add_price1 = increase_price_base(base.bit_click_add_price1, 1)

def upgrade_bits_click_multi(state: GameState) -> None:
    base = state.base
    quantum = state.quantum

    base.bits_click_multi *= (2 * quantum.more_upgrades_per_bit_upgrade_add * quantum.more_upgrades_per_bit_upgrade_multi)
    base.bit_click_multi_price = increase_price_base(base.bit_click_multi_price, 2)

def upgrade_bits_click_multi1(state: GameState) -> None:
    base = state.base
    quantum = state.quantum

    base.bits_click_multi *= (10 * quantum.more_upgrades_per_bit_upgrade_add * quantum.more_upgrades_per_bit_upgrade_multi)
    base.bit_click_multi_price1 = increase_price_base(base.bit_click_multi_price1, 10)

def upgrade_bits_second_add(state: GameState) -> None:
    base = state.base
    quantum = state.quantum

    base.bits_second_add += (1 * quantum.more_upgrades_per_bit_upgrade_add * quantum.more_upgrades_per_bit_upgrade_multi)
    base.bit_second_add_price = increase_price_base(base.bit_second_add_price, 1)

def upgrade_bits_second_add1(state: GameState) -> None:
    base = state.base
    quantum = state.quantum

    base.bits_second_add += (5 * quantum.more_upgrades_per_bit_upgrade_add * quantum.more_upgrades_per_bit_upgrade_multi)
    base.bit_second_add_price1 = increase_price_base(base.bit_second_add_price1, 1)

def upgrade_bits_second_multi(state: GameState) -> None:
    base = state.base
    quantum = state.quantum

    base.bits_second_multi *= (2 * quantum.more_upgrades_per_bit_upgrade_add * quantum.more_upgrades_per_bit_upgrade_multi)
    base.bit_second_multi_price = increase_price_base(base.bit_second_multi_price, 2)

def upgrade_bits_second_multi1(state: GameState) -> None:
    base = state.base
    quantum = state.quantum

    base.bits_second_multi *= (10 * quantum.more_upgrades_per_bit_upgrade_add * quantum.more_upgrades_per_bit_upgrade_multi)
    base.bit_second_multi_price1 = increase_price_base(base.bit_second_multi_price1, 10)

def upgrade_afk_time(state: GameState) -> None:
    meta = state.not_reseting
    meta.afk_time += 600
    meta.afk_time_price = increase_price_base(meta.afk_time_price, 1)

def upgrade_quantum_formula(state: GameState) -> None:
    quantum = state.quantum

    quantum.quantum_formula = ((2 * quantum.quantum_formula) ** 0.5) ** 0.5
    quantum.improve_quantum_formula_price = increase_price_quantum(quantum.improve_quantum_formula_price, 20)

def upgrade_base_bit_click_add(state: GameState) -> None:
    quantum = state.quantum

    quantum.base_bit_click_add += 20
    quantum.base_bit_click_add_price = increase_price_quantum(quantum.base_bit_click_add_price, 2)

def upgrade_base_bit_click_multi(state: GameState) -> None:
    quantum = state.quantum

    quantum.base_bit_click_multi *= 20
    quantum.base_bit_click_multi_price = increase_price_quantum(quantum.base_bit_click_multi_price, 10)


def upgrade_base_bit_second_add(state: GameState) -> None:
    quantum = state.quantum

    quantum.base_bit_second_add += 20
    quantum.base_bit_second_add_price = increase_price_quantum(quantum.base_bit_second_add_price, 2)

def upgrade_base_bit_second_multi(state: GameState) -> None:
    quantum = state.quantum

    quantum.base_bit_second_multi *= 20
    quantum.base_bit_second_multi_price = increase_price_quantum(quantum.base_bit_second_multi_price, 10)


def upgrade_qbit_per_qubit_add(state: GameState) -> None:
    quantum = state.quantum

    quantum.qbit_per_qbit_earned_add += 1
    quantum.qbit_per_qbit_earned_add_price = increase_price_quantum(quantum.qbit_per_qbit_earned_add_price, 10)

def upgrade_qbit_per_qubit_multi(state: GameState) -> None:
    quantum = state.quantum

    quantum.qbit_per_qbit_earned_multi *= 2
    quantum.qbit_per_qbit_earned_multi_price = increase_price_quantum(quantum.qbit_per_qbit_earned_multi_price, 200)

def upgrade_upgrade_per_upgrade_add(state: GameState) -> None:
    quantum = state.quantum

    quantum.more_upgrades_per_bit_upgrade_add += 1
    quantum.more_upgrades_per_bit_upgrade_add_price = increase_price_quantum(quantum.more_upgrades_per_bit_upgrade_add_price, 10)

def upgrade_upgrade_per_upgrade_multi(state: GameState) -> None:
    quantum = state.quantum

    quantum.more_upgrades_per_bit_upgrade_multi *= 2
    quantum.more_upgrades_per_bit_upgrade_multi_price = increase_price_quantum(quantum.more_upgrades_per_bit_upgrade_multi_price, 200)

def upgrade_entangled_formula(state: GameState) -> None:
    entangled = state.entangled

    entangled.entangled_formula = (2 * entangled.entangled_formula) ** 0.5
    entangled.improve_entangled_formula_price = increase_price_entangled(entangled.improve_entangled_formula_price, 1)

def upgrade_entangled_base_bit_click_add(state: GameState) -> None:
    entangled = state.entangled

    entangled.base_bit_click_add += 10000
    entangled.base_bit_click_add_price = increase_price_entangled(entangled.base_bit_click_add_price, 1)

def upgrade_entangled_base_bit_click_multi(state: GameState) -> None:
    entangled = state.entangled

    entangled.base_bit_click_multi *= 10000
    entangled.base_bit_click_multi_price = increase_price_entangled(entangled.base_bit_click_multi_price, 1)

def upgrade_entangled_base_bit_second_add(state: GameState) -> None:
    entangled = state.entangled

    entangled.base_bit_second_add += 10000
    entangled.base_bit_second_add_price = increase_price_entangled(entangled.base_bit_second_add_price, 1)

def upgrade_entangled_base_bit_second_multi(state: GameState) -> None:
    entangled = state.entangled

    entangled.base_bit_second_multi *= 10000
    entangled.base_bit_second_multi_price = increase_price_entangled(entangled.base_bit_second_multi_price, 1)

def upgrade_entangled_base_qbit_second_add(state: GameState) -> None:
    entangled = state.entangled

    entangled.base_quantum_second_add += 1
    entangled.base_quantum_second_add_price = increase_price_entangled(entangled.base_quantum_second_add_price, 1)

def upgrade_entangled_base_qbit_second_multi(state: GameState) -> None:
    entangled = state.entangled

    entangled.base_quantum_second_multi *= 2
    entangled.base_quantum_second_multi_price = increase_price_entangled(entangled.base_quantum_second_multi_price, 1)

def upgrade_ebit_per_ebit_add(state: GameState) -> None:
    entangled = state.entangled

    entangled.ebit_per_ebit_earned_add += 1
    entangled.ebit_per_ebit_earned_add_price = increase_price_entangled(entangled.ebit_per_ebit_earned_add_price, 1)

def upgrade_ebit_per_ebit_multi(state: GameState) -> None:
    entangled = state.entangled

    entangled.ebit_per_ebit_earned_multi *= 2
    entangled.ebit_per_ebit_earned_multi_price = increase_price_entangled(entangled.ebit_per_ebit_earned_multi_price, 1)

@dataclass(frozen=True)
class UpgradeDef:
    key: str
    label: str
    price_attr: str
    currency: str
    action: Callable[[GameState], None]

UPGRADES_BY_MENU = {
    "base": [
        UpgradeDef(
            "base_click_add",
            "+1 bits/click",
            "bit_click_add_price",
            "base",
            upgrade_bits_click_add,
        ),
        UpgradeDef(
            "base_second_add",
            "+1 bits/second",
            "bit_second_add_price",
            "base",
            upgrade_bits_second_add,
        ),
        UpgradeDef(
            "base_click_add1",
            "+5 bits/click",
            "bit_click_add_price1",
            "base",
            upgrade_bits_click_add1,
        ),
        UpgradeDef(
            "base_second_add1",
            "+5 bits/second",
            "bit_second_add_price1",
            "base",
            upgrade_bits_second_add1,
        ),
        UpgradeDef(
            "base_click_multi",
            "*2 bits/click",
            "bit_click_multi_price",
            "base",
            upgrade_bits_click_multi,
        ),
        UpgradeDef(
            "base_second_multi",
            "*2 bits/second",
            "bit_second_multi_price",
            "base",
            upgrade_bits_second_multi,
        ),
        UpgradeDef(
            "base_click_multi1",
            "*10 bits/click",
            "bit_click_multi_price1",
            "base",
            upgrade_bits_click_multi1,
        ),
        UpgradeDef(
            "base_second_multi1",
            "*10 bits/second",
            "bit_second_multi_price1",
            "base",
            upgrade_bits_second_multi1,
        ),
        UpgradeDef(
            "afk_time",
            "+10 min afk",
            "afk_time_price",
            "base",
            upgrade_afk_time,
        ),
    ],
    "quantum": [
        UpgradeDef(
            "quantum_formula",
            "better formula",
            "improve_quantum_formula_price",
            "quantum",
            upgrade_quantum_formula,
        ),
        UpgradeDef(
            "quantum_click_add",
            "+20 bits/click",
            "base_bit_click_add_price",
            "quantum",
            upgrade_base_bit_click_add,
        ),
        UpgradeDef(
            "quantum_click_multi",
            "*20 bits/click",
            "base_bit_click_multi_price",
            "quantum",
            upgrade_base_bit_click_multi,
        ),
        UpgradeDef(
            "quantum_second_add",
            "+20 bits/second",
            "base_bit_second_add_price",
            "quantum",
            upgrade_base_bit_second_add,
        ),
        UpgradeDef(
            "quantum_second_multi",
            "*20 bits/second",
            "base_bit_second_multi_price",
            "quantum",
            upgrade_base_bit_second_multi,
        ),
        UpgradeDef(
            "qbit_per_qbit_add",
            "+1 qbit per qbit",
            "qbit_per_qbit_earned_add_price",
            "quantum",
            upgrade_qbit_per_qubit_add,
        ),
        UpgradeDef(
            "qbit_per_qbit_multi",
            "*2 qbit per qbit",
            "qbit_per_qbit_earned_multi_price",
            "quantum",
            upgrade_qbit_per_qubit_multi,
        ),
        UpgradeDef(
            "upgrade_per_upgrade_add",
            "+1 from bit upgrade",
            "more_upgrades_per_bit_upgrade_add_price",
            "quantum",
            upgrade_upgrade_per_upgrade_add,
        ),
        UpgradeDef(
            "upgrade_per_upgrade_multi",
            "*2 from bit upgrade",
            "more_upgrades_per_bit_upgrade_multi_price",
            "quantum",
            upgrade_upgrade_per_upgrade_multi,
        ),
    ],
    "entangled": [
        UpgradeDef(
            "entangled_formula",
            "better formula",
            "improve_entangled_formula_price",
            "entangled",
            upgrade_entangled_formula,
        ),
        UpgradeDef(
            "entangled_click_add",
            "+10000 bits/click",
            "base_bit_click_add_price",
            "entangled",
            upgrade_entangled_base_bit_click_add,
        ),
        UpgradeDef(
            "entangled_click_multi",
            "*10000 bits/click",
            "base_bit_click_multi_price",
            "entangled",
            upgrade_entangled_base_bit_click_multi,
        ),
        UpgradeDef(
            "entangled_second_add",
            "+10000 bits/second",
            "base_bit_second_add_price",
            "entangled",
            upgrade_entangled_base_bit_second_add,
        ),
        UpgradeDef(
            "entangled_second_multi",
            "*10000 bits/second",
            "base_bit_second_multi_price",
            "entangled",
            upgrade_entangled_base_bit_second_multi,
        ),
        UpgradeDef(
            "entangled_qbit_second_add",
            "+1 qbits/second",
            "base_quantum_second_add_price",
            "entangled",
            upgrade_entangled_base_qbit_second_add,
        ),
        UpgradeDef(
            "entangled_qbit_second_multi",
            "*2 qbits/second",
            "base_quantum_second_multi_price",
            "entangled",
            upgrade_entangled_base_qbit_second_multi,
        ),
        UpgradeDef(
            "ebit_per_ebit_add",
            "+1 ebit per ebit",
            "ebit_per_ebit_earned_add_price",
            "entangled",
            upgrade_ebit_per_ebit_add,
        ),
        UpgradeDef(
            "ebit_per_ebit_multi",
            "*2 ebit per ebit",
            "ebit_per_ebit_earned_multi_price",
            "entangled",
            upgrade_ebit_per_ebit_multi,
        ),
    ],
    "super_state": [],
}

UPGRADES_BY_KEY = {
    upgrade.key: upgrade
    for menu in UPGRADES_BY_MENU.values()
    for upgrade in menu
}