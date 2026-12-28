from dataclasses import dataclass
from math import log10
from logic.upgrades.quantum import Quantum

@dataclass
class Bits:         # base stats that build the whole game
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

# upgrades v

    def increase_price(self, price: int, multiplier) -> int:
        price_increase = int(log10(price)) * multiplier
        return price * price_increase

    def upgrade_bits_click_add(self):
        self.bits_click_add += 1 * (Quantum.more_upgrades_per_bit_upgrade_add * Quantum.more_upgrades_per_bit_upgrade_multi)
        self.bit_click_add_price = self.increase_price(self.bit_click_add_price, 1)

    def upgrade_bits_click_add1(self):
        self.bits_click_add += 5 * (Quantum.more_upgrades_per_bit_upgrade_add * Quantum.more_upgrades_per_bit_upgrade_multi)
        self.bit_click_add_price1 = self.increase_price(self.bit_click_add_price1, 1)

    def upgrade_bits_click_multi(self):
        self.bits_click_multi *= 2 * (Quantum.more_upgrades_per_bit_upgrade_add * Quantum.more_upgrades_per_bit_upgrade_multi)
        self.bit_click_multi_price = self.increase_price(self.bit_click_multi_price, 2)

    def upgrade_bits_click_multi1(self):
        self.bits_click_multi *= 10 * (Quantum.more_upgrades_per_bit_upgrade_add * Quantum.more_upgrades_per_bit_upgrade_multi)
        self.bit_click_multi_price1 = self.increase_price(self.bit_click_multi_price1, 10)

    def upgrade_bits_second_add(self):
        self.bits_second_add += 1 * (Quantum.more_upgrades_per_bit_upgrade_add * Quantum.more_upgrades_per_bit_upgrade_multi)
        self.bit_second_add_price = self.increase_price(self.bit_second_add_price, 1)

    def upgrade_bits_second_add1(self):
        self.bits_second_add += 5 * (Quantum.more_upgrades_per_bit_upgrade_add * Quantum.more_upgrades_per_bit_upgrade_multi)
        self.bit_second_add_price1 = self.increase_price(self.bit_second_add_price1, 1)

    def upgrade_bits_second_multi(self):
        self.bits_second_multi *= 2 * (Quantum.more_upgrades_per_bit_upgrade_add * Quantum.more_upgrades_per_bit_upgrade_multi)
        self.bit_second_multi_price = self.increase_price(self.bit_second_multi_price, 2)

    def upgrade_bits_second_multi1(self):
        self.bits_second_multi *= 10 * (Quantum.more_upgrades_per_bit_upgrade_add * Quantum.more_upgrades_per_bit_upgrade_multi)
        self.bit_second_multi_price1 = self.increase_price(self.bit_second_multi_price1, 10)