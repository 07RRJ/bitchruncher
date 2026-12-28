# import functions, ui, background_functions
# import os, sys, json, hashlib
import tkinter as tk
from desktop_shortcut import create_desktop_shortcut
import sys, os
from utils.helpers.raw_to_human import number_converter
from dataclasses import dataclass, asdict
from utils.helpers.save_load import save, load
from threading import Thread
from tkinter import messagebox
from math import log10
from time import time, sleep

click_combo = 0
run_threads = True

if __name__ == "__main__":
    create_desktop_shortcut("BitChruncher.lnk")

@dataclass
class base:         # base stats that build the whole game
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
        price_increase = max(1, int(log10(price) // 2)) * 2 * multiplier
        return price * price_increase

    def upgrade_bits_click_add(self):
        self.bits_click_add += 1 * (quantum.more_upgrades_per_bit_upgrade_add * quantum.more_upgrades_per_bit_upgrade_multi)
        self.bit_click_add_price = self.increase_price(self.bit_click_add_price, 1)

    def upgrade_bits_click_add1(self):
        self.bits_click_add += 5 * (quantum.more_upgrades_per_bit_upgrade_add * quantum.more_upgrades_per_bit_upgrade_multi)
        self.bit_click_add_price1 = self.increase_price(self.bit_click_add_price1, 1)

    def upgrade_bits_click_multi(self):
        self.bits_click_multi *= 2 * (quantum.more_upgrades_per_bit_upgrade_add * quantum.more_upgrades_per_bit_upgrade_multi)
        self.bit_click_multi_price = self.increase_price(self.bit_click_multi_price, 2)

    def upgrade_bits_click_multi1(self):
        self.bits_click_multi *= 10 * (quantum.more_upgrades_per_bit_upgrade_add * quantum.more_upgrades_per_bit_upgrade_multi)
        self.bit_click_multi_price1 = self.increase_price(self.bit_click_multi_price1, 10)

    def upgrade_bits_second_add(self):
        self.bits_second_add += 1 * (quantum.more_upgrades_per_bit_upgrade_add * quantum.more_upgrades_per_bit_upgrade_multi)
        self.bit_second_add_price = self.increase_price(self.bit_second_add_price, 1)

    def upgrade_bits_second_add1(self):
        self.bits_second_add += 5 * (quantum.more_upgrades_per_bit_upgrade_add * quantum.more_upgrades_per_bit_upgrade_multi)
        self.bit_second_add_price1 = self.increase_price(self.bit_second_add_price1, 1)

    def upgrade_bits_second_multi(self):
        self.bits_second_multi *= 2 * (quantum.more_upgrades_per_bit_upgrade_add * quantum.more_upgrades_per_bit_upgrade_multi)
        self.bit_second_multi_price = self.increase_price(self.bit_second_multi_price, 2)

    def upgrade_bits_second_multi1(self):
        self.bits_second_multi *= 10 * (quantum.more_upgrades_per_bit_upgrade_add * quantum.more_upgrades_per_bit_upgrade_multi)
        self.bit_second_multi_price1 = self.increase_price(self.bit_second_multi_price1, 10)

# calculations and shii v


@dataclass
class quantum:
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
        price_increase = max(1, int(log10(price) // 2)) * 2 * multiplier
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

@dataclass
class entangled:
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
    

@dataclass            # comming soon, just need to fix the whole rest of the game first
class super_state:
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

@dataclass
class bits_available:
    quantum_bits_available: int = 0
    entangled_bits_available: int = 0
    super_bits_available: int = 0

    def qbits_available(self):
        while run_threads:
            if int(log10(max(1, base_.bits))) >= 10:
                self.quantum_bits_available = int(log10(base_.bits) / quantum_.quantum_formula)
            else:
                self.quantum_bits_available = 0
            sleep(1)

    def ebits_available(self):
        while run_threads:
            if int(log10(max(1, base_.bits))) >= 1000:
                self.entangled_bits_available = int(log10(base_.bits) / entangled_.entangled_formula)
            else:
                self.entangled_bits_available = 0
            sleep(1)

    def ssbits_available(self):
        if run_threads:
            if int(log10(max(1, base_.bits))) >= 100000:
                self.super_bits_available = int(log10(base_.bits) / super_state_.super_formula)
            else:
                self.super_bits_available = 0
            sleep(1)

    def commit_quantum(self):
        if self.quantum_bits_available >= 1:
            quantum_.bits += self.quantum_bits_available *  max(1, quantum_.qbit_per_qbit_earned_add) * max(1, quantum_.qbit_per_qbit_earned_multi)
            for key, value in DEFULT_DATA["base"].items():
                setattr(base_, key, value)
            calc_total_bits_click()
            calc_total_bits_second()
            update_buttons()

    def commit_entangelment(self):
        if self.entangled_bits_available >= 1:
            entangled_.bits += self.entangled_bits_available * max(1, entangled_.ebit_per_ebit_earned_add) * max(1, entangled_.ebit_per_ebit_earned_multi)
            for key, value in DEFULT_DATA["base"].items():
                setattr(base_, key, value)
            for key, value in DEFULT_DATA["quantum"].items():
                setattr(quantum_, key, value)
            calc_total_bits_click()
            calc_total_bits_second()
            update_buttons()

    def commit_super_state(self):
        if self.super_bits_available >= 1:
            super_state_.bits += self.super_bits_available
            for key, value in DEFULT_DATA["base"].items():
                setattr(base_, key, value)
            for key, value in DEFULT_DATA["quantum"].items():
                setattr(quantum_, key, value)
            for key, value in DEFULT_DATA["entangled"].items():
                setattr(entangled_, key, value)
            calc_total_bits_click()
            calc_total_bits_second()
            calc_total_qbits_second()
            update_buttons()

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

base_ = base()
quantum_ = quantum()
entangled_ = entangled()
super_state_ = super_state()
not_reseting_ = not_reseting()
bits_available_ = bits_available()

def calc_total_bits_click():
    base_.total_bits_click = (base_.bits_click_add * base_.bits_click_multi) * (quantum_.base_bit_click_add * quantum_.base_bit_click_multi) * (entangled_.base_bit_click_add * entangled_.base_bit_click_multi)
    display_bits_click.config(text=f"bits/click: {number_converter(base_.total_bits_click)}")

def calc_total_bits_second():
    base_.total_bits_second = (base_.bits_second_add * base_.bits_second_multi) * (quantum_.base_bit_second_add * quantum_.base_bit_second_multi) * (entangled_.base_bit_second_add * entangled_.base_bit_second_multi)
    display_bits_second.config(text=f"bits/second: {number_converter(base_.total_bits_second)}")

def calc_total_qbits_second():
    entangled_.total_qbits_second = entangled_.base_quantum_second_add * entangled_.base_quantum_second_multi
    display_qbits_second.config(text=f"qbits/second: {number_converter(entangled_.total_qbits_second)}")

def calc_afk_gains(afk_time):
    save_time = int(time() - afk_time)
    if save_time < 0:
        messagebox.showwarning("=_=", "are you playing with the pc time to cheat....\nseriusly.... this is a game i spent time doing\njust for the fuucks sace\nits not serius so just play it legit\nik its ass..... but tell me that instead of this....")
        save(DEFULT_DATA)
    elif save_time > 0:
        base_.total_bits_second = (base_.bits_second_add * base_.bits_second_multi) * (quantum_.base_bit_second_add * quantum_.base_bit_second_multi) * (entangled_.base_bit_second_add * entangled_.base_bit_second_multi)
        entangled_.total_qbits_second = entangled_.base_quantum_second_add * entangled_.base_quantum_second_multi
        if save_time < not_reseting_.afk_time:
            afk_base_bits = base_.total_bits_second * save_time 
            afk_quantum_bits = entangled_.total_qbits_second * save_time
        else:
            afk_base_bits = base_.total_bits_second * not_reseting_.afk_time
            afk_quantum_bits = entangled_.total_qbits_second * not_reseting_.afk_time
        base_.bits += afk_base_bits
        quantum_.bits += afk_quantum_bits
        root.after(10000, messagebox.showinfo("wb", f"you were afk: {save_time // 60} min\nyou earned:\nbits: {number_converter(afk_base_bits)}\nqbits: {number_converter(afk_quantum_bits)}"))

def bits_click():
    base_.bits += base_.total_bits_click
    not_reseting_.total_clicks += 1
    if root.winfo_exists:
        display_total_clicks.config(text=f"total clicks: {not_reseting_.total_clicks}")
    Thread(target=autoclick_detect).start()

def autoclick_detect():
    global click_combo
    if run_threads:
        click_combo += 1
        sleep(1)
        if click_combo > 15:
            messagebox.showwarning("=_=", "smth sus is going on\nare you using a autoclicker?")
        click_combo -= 1
    else:
        click_combo = 0

def bits_second():
    while run_threads:
        base_.bits += base_.total_bits_second
        sleep(1)

def qbits_second():
    while run_threads:
        quantum_.bits += entangled_.total_qbits_second
        sleep(1)

DEFULT_DATA = {
    "base": asdict(base_),
    "quantum": asdict(quantum_),
    "entangled": asdict(entangled_),
    "super_state": asdict(super_state_),
    "not_reseting": asdict(not_reseting_),
    "save_time": time()
}
def save_the_game():
    save_data = {
    "base": asdict(base_),
    "quantum": asdict(quantum_),
    "entangled": asdict(entangled_),
    "super_state": asdict(super_state_),
    "not_reseting": asdict(not_reseting_),
    "save_time": time() 
    }
    save(save_data)
    messagebox.showinfo("meow", "game saved")


# tkinter v

root = tk.Tk()
root.title("bitchruncher")
root.config(bg = "white")
width = 400
height = 500
root.minsize(width = width, height = height)
root.geometry(f"{width}x{height}")

# save/load
bits_menu = tk.Frame(bg="white")
if __name__ == "__main__":
    save_file_data = load(DEFULT_DATA)
    if save_file_data != DEFULT_DATA:
        base_ = base(**save_file_data["base"])
        quantum_ = quantum(**save_file_data["quantum"])
        entangled_ = entangled(**save_file_data["entangled"])
        super_state_ = super_state(**save_file_data["super_state"])
        not_reseting_ = not_reseting(**save_file_data["not_reseting"])

        calc_afk_gains(save_file_data["save_time"])

    save_data = {
    "base": asdict(base_),
    "quantum": asdict(quantum_),
    "entangled": asdict(entangled_),
    "super_state": asdict(super_state_),
    "not_reseting": asdict(not_reseting_),
    "save_time": time() 
    }
    save(save_data)

# upgrade menues:
bits_menu.grid(row=0, rowspan=2, column=0, columnspan=3)
stat_menu = tk.Frame(bg="white")
stat_menu.grid(row=0, rowspan=2, column=2, sticky="ne")
display_menues = tk.Frame()
display_menues.grid(row=3, column=0, columnspan=3, sticky="nsew")
base_menu = tk.Frame()
base_menu.grid(row=4, rowspan=3, column=0, columnspan=3, sticky="nsew")
quantum_menu = tk.Frame()
quantum_menu.grid(row=4, rowspan=3, column=0, columnspan=3, sticky="nsew")
quantum_menu.grid_remove()
entangled_menu = tk.Frame()
entangled_menu.grid(row=4, rowspan=3, column=0, columnspan=3, sticky="nsew")
entangled_menu.grid_remove() 
super_state_menu = tk.Frame()
super_state_menu.grid(row=4, rowspan=3, column=0, columnspan=3, sticky="nsew")
super_state_menu.grid_remove()

display_bits = tk.Label(bits_menu, text=f"bits: {base_.bits}", bg="white", font="green")
display_bits.grid(row=0)
display_qbits = tk.Label(bits_menu, text=f"qbits: {quantum_.bits}", bg="white", font="green")
display_qbits.grid(row=1)
display_qbits.grid_remove()
display_ebits = tk.Label(bits_menu, text=f"ebits: {entangled_.bits}", bg="white", font="green")
display_ebits.grid(row=2)
display_ebits.grid_remove()
display_ssbits = tk.Label(bits_menu, text=f"ssbits: {super_state_.bits}", bg="white", font="green")
display_ssbits.grid(row=3)
display_ssbits.grid_remove()

class update_bits_display:
    @staticmethod
    def bits():
        global after_id
        if root.winfo_exists():
            new_bits_text = f"bits: {number_converter(base_.bits)}"
            if display_bits.cget("text") != new_bits_text:
                display_bits.config(text=new_bits_text)
            after_id = root.after(100, update_bits_display.bits)

    @staticmethod
    def reached_quantum():
        global after_id1
        if root.winfo_exists():
            if int(log10(max(1, base_.bits))) >= 10 or quantum_.quantum == True:
                quantum_.quantum = True
                display_qbits.grid()
                show_quantum_menu.grid()
                display_menues.grid_columnconfigure(1, weight = 1, uniform = "equal")
                after_id1 = root.after(1000, update_bits_display.qbits)
                Thread(target=bits_available_.qbits_available).start()
            else:
                after_id1 = root.after(1000, update_bits_display.reached_quantum)

    @staticmethod
    def reached_entangelment():
        global after_id2
        if root.winfo_exists():
            if int(log10(max(1, base_.bits))) >= 1000 or entangled_.entangled == True:
                entangled_.entangled = True
                display_ebits.grid()
                display_qbits_second.grid()
                show_entangled_menu.grid(columnspan=2)
                after_id2 = root.after(1000, update_bits_display.ebits)
                display_menues.grid_rowconfigure(1, weight = 1, uniform = "equal")
                Thread(target=bits_available_.ebits_available).start()
            else:
                after_id2 = root.after(1000, update_bits_display.reached_entangelment)

    @staticmethod
    def reached_super_state():
        global after_id3
        if root.winfo_exists():
            if int(log10(max(1, base_.bits))) >= 100000 or super_state_.super_state == True:
                super_state_.super_state = True
                display_ssbits.grid()
                show_super_state_menu.grid()
                show_entangled_menu.grid(columnspan=1)
                after_id3 = root.after(1000, update_bits_display.ssbits)
                Thread(target=bits_available_.ssbits_available).start()
            else:
                after_id3 = root.after(1000, update_bits_display.reached_super_state)

    @staticmethod
    def qbits():
        global after_id1
        if root.winfo_exists():
            new_qbits_text = f"qbits: {number_converter(quantum_.bits)}"
            if display_qbits.cget("text") != new_qbits_text:
                display_qbits.config(text=new_qbits_text)
            new_qbits_avaiable = f"quantum for: {bits_available_.quantum_bits_available} qbits"
            if show_quantum_button.cget("text") != new_qbits_avaiable:
                show_quantum_button.config(text=new_qbits_avaiable)
            after_id1 = root.after(1000, update_bits_display.qbits)

    @staticmethod
    def ebits():
        global after_id2
        if root.winfo_exists():
            new_ebits_text = f"ebits: {number_converter(entangled_.bits)}"
            if display_ebits.cget("text") != new_ebits_text:
                display_ebits.config(text=new_ebits_text)
            new_ebits_available = f"entangle for: {bits_available_.entangled_bits_available} ebits"
            if show_entangelment_button.cget("text") != new_ebits_available:
                show_entangelment_button.config(text=new_ebits_available)
            after_id2 = root.after(1000, update_bits_display.ebits)

    @staticmethod
    def ssbits():
        global after_id3
        if root.winfo_exists():
            new_ssbits_text = f"ssbits: {number_converter(super_state_.bits)}"
            if display_ssbits.cget("text") != new_ssbits_text:
                display_ssbits.config(text=new_ssbits_text)
            new_ssbits_avaialble = f"super state for: {bits_available_.super_bits_available} ssbits"
            if show_super_state_button.cget("text") != new_ssbits_avaialble:
                show_super_state_button.config(text=new_ssbits_avaialble)
            after_id3 = root.after(1000, update_bits_display.ssbits)

after_id = root.after(1000, update_bits_display.bits)
after_id1 = root.after(1000, update_bits_display.reached_quantum)
after_id2 = root.after(1001, update_bits_display.reached_entangelment)
after_id3 = root.after(1002, update_bits_display.reached_super_state)

display_total_clicks = tk.Label(stat_menu, text=f"total clicks: {not_reseting_.total_clicks}", bg="white")
display_total_clicks.grid(row=0, column=0, sticky="e")
display_bits_click = tk.Label(stat_menu, text=f"bits/click: {number_converter(base_.total_bits_click)}", bg="white")
display_bits_click.grid(row=1, column=0, sticky="e")
display_bits_second = tk.Label(stat_menu, text=f"bits/second: {number_converter(base_.total_bits_second)}", bg="white")
display_bits_second.grid(row=2, column=0, sticky="e")
display_qbits_second = tk.Label(stat_menu, text=f"qbits/second: {number_converter(entangled_.total_qbits_second)}", bg="white")
display_qbits_second.grid(row=3, column=0, sticky="e")
display_qbits_second.grid_remove()

def show_the_base_menue():
    show_base_menu.config(state="disabled", bg="lightgray")
    show_quantum_menu.config(state="normal", bg="SystemButtonFace")
    show_entangled_menu.config(state="normal", bg="SystemButtonFace")
    show_super_state_menu.config(state="normal", bg="SystemButtonFace")
    base_menu.grid()
    quantum_menu.grid_remove()
    entangled_menu.grid_remove()
    super_state_menu.grid_remove()

    show_quantum_button.grid_remove()
    show_entangelment_button.grid_remove()
    show_super_state_button.grid_remove()
def show_the_quantum_menue():
    show_base_menu.config(state="normal", bg="SystemButtonFace")
    show_quantum_menu.config(state="disabled", bg="lightgray")
    show_entangled_menu.config(state="normal", bg="SystemButtonFace")
    show_super_state_menu.config(state="normal", bg="SystemButtonFace")
    base_menu.grid_remove()
    quantum_menu.grid()
    entangled_menu.grid_remove()
    super_state_menu.grid_remove()

    show_quantum_button.grid()
    show_entangelment_button.grid_remove()
    show_super_state_button.grid_remove()
def show_the_entangled_menue():
    show_base_menu.config(state="normal", bg="SystemButtonFace")
    show_quantum_menu.config(state="normal", bg="SystemButtonFace")
    show_entangled_menu.config(state="disabled", bg="lightgray")
    show_super_state_menu.config(state="normal", bg="SystemButtonFace")
    base_menu.grid_remove()
    quantum_menu.grid_remove()
    entangled_menu.grid()
    super_state_menu.grid_remove()

    show_quantum_button.grid_remove()
    show_entangelment_button.grid()
    show_super_state_button.grid_remove()
def show_the_super_state_menue():
    show_base_menu.config(state="normal", bg="SystemButtonFace")
    show_quantum_menu.config(state="normal", bg="SystemButtonFace")
    show_entangled_menu.config(state="normal", bg="SystemButtonFace")
    show_super_state_menu.config(state="disabled", bg="lightgray")
    base_menu.grid_remove()
    quantum_menu.grid_remove()
    entangled_menu.grid_remove()
    super_state_menu.grid()

    show_quantum_button.grid_remove()
    show_entangelment_button.grid_remove()
    show_super_state_button.grid()

show_base_menu = tk.Button(display_menues, text="base", state="disabled", bg="lightgray", command=lambda: show_the_base_menue())
show_base_menu.grid(row=0, column=0, sticky="nsew")

show_quantum_menu = tk.Button(display_menues, text="quantum", command=lambda: show_the_quantum_menue())
show_quantum_menu.grid(row=0, column=1, sticky="nsew")
show_quantum_menu.grid_remove()
show_quantum_button = tk.Button(text=f"quantum for: {bits_available_.quantum_bits_available} qbits", command=lambda: bits_available_.commit_quantum())
show_quantum_button.grid(row=1, column=0, columnspan=2, sticky="sw")
show_quantum_button.grid_remove()

show_entangled_menu = tk.Button(display_menues, text="entangled", command=lambda: show_the_entangled_menue())
show_entangled_menu.grid(row=1, column=0, sticky="nsew")
show_entangled_menu.grid_remove()
show_entangelment_button = tk.Button(text=f"entangle for: {bits_available_.quantum_bits_available} ebits", command=lambda: bits_available_.commit_entangelment())
show_entangelment_button.grid(row=1, column=0, columnspan=2, sticky="sw")
show_entangelment_button.grid_remove()

show_super_state_menu = tk.Button(display_menues, text="super state", command=lambda: show_the_super_state_menue())
show_super_state_menu.grid(row=1, column=1, sticky="nsew")
show_super_state_menu.grid_remove()
show_super_state_button = tk.Button(text=f"super state for: {bits_available_.super_bits_available} ssbits", command=lambda: bits_available_.commit_super_state())
show_super_state_button.grid(row=1, column=0, columnspan=2, sticky="sw")
show_super_state_button.grid_remove()

button_info = {
    base_menu: [
        [0, 0, base_.upgrade_bits_click_add, "+1 bits/click", "bit_click_add_price", base_],
        [0, 1, base_.upgrade_bits_second_add, "+1 bits/second", "bit_second_add_price", base_],
        [0, 2, base_.upgrade_bits_click_add1, "+5 bits/click", "bit_click_add_price1", base_],
        [1, 0, base_.upgrade_bits_second_add1, "+5 bits/second", "bit_second_add_price1", base_],
        [1, 1, base_.upgrade_bits_click_multi, "*2 bits/click","bit_click_multi_price", base_],
        [1, 2, base_.upgrade_bits_second_multi, "*2 bits/second", "bit_second_multi_price", base_],
        [2, 0, base_.upgrade_bits_click_multi1, "*10 bits/click", "bit_click_multi_price1", base_],
        [2, 1, base_.upgrade_bits_second_multi1, "*10 bits/second","bit_second_multi_price1", base_],
        [2, 2, not_reseting_.upgrade_afk_time, "+10 min afk", "afk_time_price", not_reseting_],
    ],
    quantum_menu: [
        [0, 0, quantum_.upgrade_quantum_formula, "better formula", "improve_quantum_formula_price", quantum_],
        [0, 1, quantum_.upgrade_base_bit_click_add, "+20 bits/click", "base_bit_click_add_price", quantum_],
        [0, 2, quantum_.upgrade_base_bit_click_multi, "*20 bits/click", "base_bit_click_multi_price", quantum_],
        [1, 0, quantum_.upgrade_base_bit_second_add, "+20 bits/second", "base_bit_second_add_price", quantum_],
        [1, 1, quantum_.upgrade_base_bit_second_multi, "*20 bits/second", "base_bit_second_multi_price", quantum_],
        [1, 2, quantum_.upgrade_qbit_per_qubit_add, "+1 qbit per qbit", "qbit_per_qbit_earned_add_price", quantum_],
        [2, 0, quantum_.upgrade_qbit_per_qubit_multi, "*2 qbit per qbit", "qbit_per_qbit_earned_multi_price", quantum_],
        [2, 1, quantum_.upgrade_upgrade_per_upgrade_add, "+1 from bit upgrade", "more_upgrades_per_bit_upgrade_add_price", quantum_],
        [2, 2, quantum_.upgrade_upgrade_per_upgrade_multi, "*2 from bit upgrade", "more_upgrades_per_bit_upgrade_multi_price", quantum_],
    ],
    entangled_menu: [
        [0, 0, entangled_.upgrade_entangled_formula, "better formula", "improve_entangled_formula_price", entangled_],
        [0, 1, entangled_.upgrade_base_bit_click_add, "+10000 bits/click", "base_bit_click_add_price", entangled_],
        [0, 2, entangled_.upgrade_base_bit_click_multi, "*10000 bits/click", "base_bit_click_multi_price", entangled_],
        [1, 0, entangled_.upgrade_base_bit_second_add, "+10000 bits/second", "base_bit_second_add_price", entangled_],
        [1, 1, entangled_.upgrade_base_bit_second_multi, "*10000 bits/second", "base_bit_second_multi_price", entangled_],
        [1, 2, entangled_.upgrade_base_qbit_second_add, "+1 qbits/second", "base_quantum_second_add_price", entangled_],
        [2, 0, entangled_.upgrade_base_qbit_second_multi, "*2 qbits/second", "base_quantum_second_multi_price", entangled_],
        [2, 1, entangled_.upgrade_ebit_per_ebit_add, "+1 ebit per ebit", "ebit_per_ebit_earned_add_price", entangled_],
        [2, 2, entangled_.upgrade_ebit_per_ebit_multi, "*2 ebit per ebit", "ebit_per_ebit_earned_multi_price", entangled_],
    ],
    super_state_menu: [
        [0, 0, super_state_.temp, "temp", "super_formula", super_state_],
        [0, 1, super_state_.temp, "temp", "super_formula", super_state_],
        [0, 2, super_state_.temp, "temp", "super_formula", super_state_],
        [1, 0, super_state_.temp, "temp", "super_formula", super_state_],
        [1, 1, super_state_.temp, "temp", "super_formula", super_state_],
        [1, 2, super_state_.temp, "temp", "super_formula", super_state_],
        [2, 0, super_state_.temp, "temp", "super_formula", super_state_],
        [2, 1, super_state_.temp, "temp", "super_formula", super_state_],
        [2, 2, super_state_.temp, "temp", "super_formula", super_state_],
    ],
}
buttons: list = []

# for menu, upgrades in button_info.items():
#     for row, col, upgrade_func, desc, price_attr, obj in upgrades:
#         price = getattr(obj, price_attr)
#         text = f"{desc}\nPrice: {number_converter(price)}"
#         button = tk.Button(menu, text=text)
#         button.grid(row=row, column=col, sticky="nsew")
#         button.config(command=lambda b=button, uf=upgrade_func, pa=price_attr, o=obj, d=desc: upgrade_button_clicked(b, uf, pa, o, d))
#         buttons.append(button)

buttons_per_menu: dict = {menu: [] for menu in button_info.keys()}

for menu, upgrades in button_info.items():
    for row, col, upgrade_func, desc, price_attr, obj in upgrades:
        price_attr_name = str(price_attr)
        price = getattr(obj, price_attr_name)
        text = f"{desc}\nPrice: {number_converter(price)}"
        button = tk.Button(menu, text=text)
        button.grid(row=row, column=col, sticky="nsew")
        button.config(command=lambda b=button, uf=upgrade_func, pa=price_attr_name, o=obj, d=desc: upgrade_button_clicked(b, uf, pa, o, d))
        buttons_per_menu[menu].append(button)

def upgrade_button_clicked(button, upgrade_func, price_attr_name, obj, description):
    price = getattr(obj, price_attr_name)
    if obj != not_reseting_:
        correct_bits = getattr(obj, "bits")
    else:
        correct_bits = base_.bits
    if correct_bits >= price:
        if obj != not_reseting_:
            obj.bits -= price
        else:
            base_.bits -= price
        upgrade_func()
        new_price = getattr(obj, price_attr_name)
        button.config(text=f"{description}\nPrice: {number_converter(new_price)}")
        calc_total_bits_click()
        calc_total_bits_second()
        calc_total_qbits_second()

# def update_buttons():
#     for button, (menu, upgrades) in zip(buttons, button_info.items()):
#         for _, _, _, text, variable, obj in upgrades:
#             price = getattr(obj, variable)
#             button.config(text=f"{text}\nPrice: {number_converter(price)}")

def update_buttons():
    for menu, upgrades in button_info.items():
        buttons = buttons_per_menu[menu]
        for button, (_, _, _, text, price_attr, obj) in zip(buttons, upgrades):
            price = getattr(obj, price_attr)
            button.config(text=f"{text}\nPrice: {number_converter(price)}")

click_button = tk.Button(text="click me biitch", command=lambda:bits_click())
click_button.grid(row=2, column=0, columnspan=3, sticky="nsew")

save_button = tk.Button(text="save", command=lambda:save_the_game)
save_button.grid(row=0, column=0, sticky="nw")

for i in range(7):
    if i != 3:
        root.grid_rowconfigure(i, weight = 3, uniform = "equal")            # makes 1 row half the height aka the one where you switch between upgrade menues
    elif i == 3:
        root.grid_rowconfigure(i, weight = 2, uniform = "equal")
for i in range(3):          # the root columns and the whole upgrade buttons grid for each frame
    root.grid_columnconfigure(i, weight = 2, uniform = "equal")
    base_menu.grid_rowconfigure(i, weight = 2, uniform = "equal")
    base_menu.grid_columnconfigure(i, weight = 2, uniform = "equal")
    quantum_menu.grid_rowconfigure(i, weight = 2, uniform = "equal")
    quantum_menu.grid_columnconfigure(i, weight = 2, uniform = "equal")
    entangled_menu.grid_rowconfigure(i, weight = 2, uniform = "equal")
    entangled_menu.grid_columnconfigure(i, weight = 2, uniform = "equal")
    super_state_menu.grid_rowconfigure(i, weight = 2, uniform = "equal")
    super_state_menu.grid_columnconfigure(i, weight = 2, uniform = "equal")
display_menues.grid_columnconfigure(0, weight = 1, uniform = "equal")
display_menues.grid_rowconfigure(0, weight = 1, uniform = "equal")
bits_menu.grid_rowconfigure(0, weight = 1, uniform = "equal")
bits_menu.grid_columnconfigure(0, weight = 1, uniform = "equal")

calc_total_bits_click()
calc_total_bits_second()
calc_total_qbits_second()
Thread(target = bits_second).start()
Thread(target = qbits_second).start()

def on_close():
    global run_threads
    run_threads = False
    root.after_cancel(after_id)
    root.after_cancel(after_id1)
    root.after_cancel(after_id2)
    root.after_cancel(after_id3)
    root.destroy()
    if messagebox.askquestion("meow?", "meow meow meow\nmeow meow meow meow\nmeow meow\nmeow wanna save? nyah") == "yes":
        save_the_game()

root.protocol("WM_DELETE_WINDOW", on_close)

root.mainloop()