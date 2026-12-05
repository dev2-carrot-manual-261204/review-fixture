"""Inventory calculation for mangos."""


def available_mangos(stock, reserved):
    return max(0, stock - reserved)
