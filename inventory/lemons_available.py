"""Inventory calculation for lemons."""


def available_lemons(stock, reserved):
    return max(0, stock - reserved)
