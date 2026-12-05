"""Inventory calculation for plums."""


def available_plums(stock, reserved):
    return max(0, stock - reserved)
