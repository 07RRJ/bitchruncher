from math import log10
def number_converter(number):
    if number > 1e5:
        digits = int(log10(number) - 2)
        return f"{int(number / 10 ** digits)}e{digits}"
    else:
        return str(number)