"""Inventory calculation for berries."""


def available_berries(stock, reserved):
    return max(0, stock - reserved)
