from dataclasses import dataclass
from math import log10
from time import time

@dataclass
class not_reseting:
    og_save_made: float = time()
    total_clicks: int = 0
    afk_time: int = 0
    afk_time_price: int = 10

    def increase_price(self, price: int) -> int:
        price_increase = max(1, int(log10(price) // 2)) * 2
        return price * price_increase
    
    def upgrade_afk_time(self):
        self.afk_time += 600
        self.afk_time_price = self.increase_price(self.afk_time_price)