import sys
from math import log10
from time import sleep

sys.set_int_max_str_digits(1000000000)

# # import dataclasses
# class bank:
#     def __init__(self, name):
#         self.name = name
#         self.money = 0
    
#     def deposit(self, input):
#         self.money += input
    
#     def withdraw(self, output):
#         if self.money < output:
#             print("haha, you are poor")
#         else:
#             self.money -= output

# person = bank("bob")
# print(person.name, person.money)

# person.money = 100

# print(person.name, person.money)

# bank.deposit(person, 100)

# print(person.name, person.money)

# while True:
#     bank.withdraw(person, input("withdraw: "))

# the number to suffix generator v

def number_converter(number):
    if number > 1e5:
        digits = int(log10(number)- 2)
        return f"{int(number / 10 ** digits)}e{digits}"
    else:
        return str(number)

# # for i in range(1, 101):
# #     print(i, math.log10(i), math.log2(i))

# price = 10
# upgrade = 1
# total_upgrade_price_increese = 1
# while True:
#     price_increese: int = max(1, int(math.log10(price) // 2)) * 2           # GOOD SCALING
#     print(number_converter(price), price_increese, upgrade)
#     price *= price_increese
#     total_upgrade_price_increese += price_increese
#     upgrade += 1
#     if upgrade > 101:
#         print("total:", int(total_upgrade_price_increese / upgrade))
#         break

# upgrade = 0
# price = 10
# while True:
#     formula = int(2 * max(1, int(log10(price) // 10)))
#     print("no:", upgrade, price)
#     price *= formula
#     upgrade += 1
    # sleep(0.1)

bits = 1
formula = 200

# formula_upgrades = 1
# for i in range(formula_upgrades):
#     formula = ((2 * formula) ** 0.5) ** 0.5

for i in range(1000):
    if 1000 > log10(bits):
        print("no qbits gained yet but ", end="")

    print(f"from {number_converter(bits)} you would get {int(int(log10(bits))/formula)}")

    bits *= 100