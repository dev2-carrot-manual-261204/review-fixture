"""Inventory calculation for grapes."""


def available_grapes(stock, reserved):
    return max(0, stock - reserved)
