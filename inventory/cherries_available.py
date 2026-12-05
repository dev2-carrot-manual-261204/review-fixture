"""Inventory calculation for cherries."""


def available_cherries(stock, reserved):
    return max(0, stock - reserved)
