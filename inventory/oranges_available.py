"""Inventory calculation for oranges."""


def available_oranges(stock, reserved):
    return max(0, stock - reserved)
