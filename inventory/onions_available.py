"""Inventory calculation for onions."""


def available_onions(stock, reserved):
    return max(0, stock - reserved)
