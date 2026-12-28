from dataclasses import dataclass
from math import log10

@dataclass
class Entangled:
    bits: int = 0
    entangled: bool = False
    entangled_formula: float = 200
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

    def increase_price(self, price: int, multiplier) -> int:
        price_increase = max(1, int(log10(price) // 1.5)) * 2 * multiplier
        return price * price_increase
    
    def upgrade_entangled_formula(self):
        self.entangled_formula = ((2 * self.entangled_formula) ** 0.5)
        self.improve_entangled_formula_price = self.increase_price(self.improve_entangled_formula_price)
    
    def upgrade_base_bit_click_add(self):
        self.base_bit_click_add += 10000
        self.base_bit_click_add_price = self.increase_price(self.base_bit_click_add_price)
    
    def upgrade_base_bit_click_multi(self):
        self.base_bit_click_multi *= 10000
        self.base_bit_click_multi_price = self.increase_price(self.base_bit_click_multi_price)
    
    def upgrade_base_bit_second_add(self):
        self.base_bit_second_add += 10000
        self.base_bit_second_add_price = self.increase_price(self.base_bit_second_add_price)
    
    def upgrade_base_bit_second_multi(self):
        self.base_bit_second_multi += 10000
        self.base_bit_second_multi_price = self.increase_price(self.base_bit_second_multi_price)
    
    def upgrade_base_qbit_second_add(self):
        self.base_quantum_second_add += 1
        self.base_quantum_second_add_price = self.increase_price(self.base_quantum_second_add_price)
    
    def upgrade_base_qbit_second_multi(self):
        self.base_quantum_second_multi *= 2
        self.base_quantum_second_multi_price = self.increase_price(self.base_quantum_second_multi_price)
    
    def upgrade_ebit_per_ebit_add(self):
        self.ebit_per_ebit_earned_add += 1
        self.ebit_per_ebit_earned_add_price = self.increase_price(self.ebit_per_ebit_earned_add_price)
    
    def upgrade_ebit_per_ebit_multi(self):
        self.ebit_per_ebit_earned_multi *= 2
        self.ebit_per_ebit_earned_multi_price = self.increase_price(self.ebit_per_ebit_earned_multi_price)