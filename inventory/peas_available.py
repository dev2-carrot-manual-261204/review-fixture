"""Inventory calculation for peas."""


def available_peas(stock, reserved):
    return max(0, stock - reserved)
