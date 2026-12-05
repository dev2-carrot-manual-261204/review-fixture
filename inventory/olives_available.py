"""Inventory calculation for olives."""


def available_olives(stock, reserved):
    return max(0, stock - reserved)
