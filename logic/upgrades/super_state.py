from dataclasses import dataclass
from math import log10

@dataclass            # comming soon, just need to fix the whole rest of the game first
class SuperState:
    bits: int = 0
    super_state: bool = False
    super_formula: int = 20000
    improve_super_formla_price: int = 10
    # upgrade 1
    # upgrade 2
    # upgrade 3
    # upgrade 4
    # upgrade 5
    # upgrade 6
    # upgrade 7
    # upgrade 8

    def increase_price(self, price: int) -> int:
        price_increase = max(1, int(log10(price) // 2)) * 2
        return price * price_increase
    
    def temp(self):
        pass
