"""Inventory calculation for peaches."""


def available_peaches(stock, reserved):
    return max(0, stock - reserved)
