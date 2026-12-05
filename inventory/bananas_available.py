"""Inventory calculation for bananas."""


def available_bananas(stock, reserved):
    return max(0, stock - reserved)
