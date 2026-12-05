"""Inventory calculation for apples."""


def available_apples(stock, reserved):
    return max(0, stock - reserved)
