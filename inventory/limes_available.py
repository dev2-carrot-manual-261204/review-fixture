"""Inventory calculation for limes."""


def available_limes(stock, reserved):
    return max(0, stock - reserved)
