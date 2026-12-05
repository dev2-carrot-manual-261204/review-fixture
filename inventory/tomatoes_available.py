"""Inventory calculation for tomatoes."""


def available_tomatoes(stock, reserved):
    return max(0, stock - reserved)
