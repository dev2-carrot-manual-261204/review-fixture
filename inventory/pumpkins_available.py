"""Inventory calculation for pumpkins."""


def available_pumpkins(stock, reserved):
    return max(0, stock - reserved)
