"""Inventory calculation for pears."""


def available_pears(stock, reserved):
    return max(0, stock - reserved)
