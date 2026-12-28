from dataclasses import dataclass
from math import log10

@dataclass
class Quantum:
    bits: int = 0
    quantum: bool = False

    quantum_formula: float = 2          # this is how many 0´s you should have when you can get your first qbit(=
    improve_quantum_formula_price: int = 10

    base_bit_click_add: int = 1
    base_bit_click_add_price: int = 1

    base_bit_click_multi: int = 1
    base_bit_click_multi_price: int = 100

    base_bit_second_add: int = 1
    base_bit_second_add_price: int = 1

    base_bit_second_multi: int = 1
    base_bit_second_multi_price: int = 100

    qbit_per_qbit_earned_add: int = 1
    qbit_per_qbit_earned_add_price: int = 20

    qbit_per_qbit_earned_multi: int = 1
    qbit_per_qbit_earned_multi_price: int = 500

    more_upgrades_per_bit_upgrade_add: int = 1
    more_upgrades_per_bit_upgrade_add_price: int = 1000

    more_upgrades_per_bit_upgrade_multi: int = 1
    more_upgrades_per_bit_upgrade_multi_price: int = 1000

    def increase_price(self, price: int, multiplier) -> int:
        price_increase = int(log10(price)) * multiplier
        return price * price_increase
    
    def upgrade_quantum_formula(self):
        self.quantum_formula = ((2 * self.quantum_formula) ** 0.5) ** 0.5
        self.improve_quantum_formula_price = self.increase_price(self.improve_quantum_formula_price, 20)

    def upgrade_base_bit_click_add(self):
        self.base_bit_click_add += 20
        self.base_bit_click_add_price = self.increase_price(self.base_bit_click_add_price, 2)
    
    def upgrade_base_bit_click_multi(self):
        self.base_bit_click_multi *= 20
        self.base_bit_click_multi_price = self.increase_price(self.base_bit_click_multi_price, 10)
    
    def upgrade_base_bit_second_add(self):
        self.base_bit_second_add += 20
        self.base_bit_second_add_price = self.increase_price(self.base_bit_second_add_price, 2)
    
    def upgrade_base_bit_second_multi(self):
        self.base_bit_second_multi *= 20
        self.base_bit_second_multi_price = self.increase_price(self.base_bit_second_multi_price, 10)
    
    def upgrade_qbit_per_qubit_add(self):
        self.qbit_per_qbit_earned_add += 1
        self.qbit_per_qbit_earned_add_price = self.increase_price(self.qbit_per_qbit_earned_add_price, 10)
    
    def upgrade_qbit_per_qubit_multi(self):
        self.qbit_per_qbit_earned_multi *= 2
        self.qbit_per_qbit_earned_multi_price = self.increase_price(self.qbit_per_qbit_earned_multi_price, 200)
    
    def upgrade_upgrade_per_upgrade_add(self):
        self.more_upgrades_per_bit_upgrade_add += 1
        self.more_upgrades_per_bit_upgrade_add_price = self.increase_price(self.more_upgrades_per_bit_upgrade_add_price, 10)
    
    def upgrade_upgrade_per_upgrade_multi(self):
        self.more_upgrades_per_bit_upgrade_multi *= 2
        self.more_upgrades_per_bit_upgrade_multi_price = self.increase_price(self.more_upgrades_per_bit_upgrade_multi_price, 200)