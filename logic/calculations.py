from math import log10

from core.game_state import GameState

def calc_total_bits_click(state: GameState) -> int:
    base = state.base
    quantum = state.quantum
    entangled = state.entangled

    return (
        (base.bits_click_add * base.bits_click_multi) *
        (quantum.base_bit_click_add * quantum.base_bit_click_multi) *
        (entangled.base_bit_click_add * entangled.base_bit_click_multi)
    )

def calc_total_bits_second(state: GameState) -> int:
    base = state.base
    quantum = state.quantum
    entangled = state.entangled

    return (
        (base.bits_second_add * base.bits_second_multi) *
        (quantum.base_bit_second_add * quantum.base_bit_second_multi) *
        (entangled.base_bit_second_add * entangled.base_bit_second_multi)
    )

def calc_total_qbits_second(state: GameState) -> int:
    entangled = state.entangled
    return (
        entangled.base_quantum_second_add *
        entangled.base_quantum_second_multi
    )


def calc_quantum_bits_available(state: GameState) -> int:
    bits = max(1, state.base.bits)

    if int(log10(bits)) >= 10:
        return int(log10(state.base.bits) / state.quantum.quantum_formula)

    return 0

def calc_entangled_bits_available(state: GameState) -> int:
    bits = max(1, state.base.bits)

    if int(log10(bits)) >= 100:
        return int(log10(state.base.bits) / state.entangled.entangled_formula)

    return 0

def calc_super_bits_available(state: GameState) -> int:
    bits = max(1, state.base.bits)

    if int(log10(bits)) >= 1000:
        return int(log10(state.base.bits) / state.super_state.super_formula)

    return 0