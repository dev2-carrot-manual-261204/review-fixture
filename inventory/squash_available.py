"""Inventory calculation for squash."""


def available_squash(stock, reserved):
    return max(0, stock - reserved)
