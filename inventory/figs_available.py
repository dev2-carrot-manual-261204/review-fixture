"""Inventory calculation for figs."""


def available_figs(stock, reserved):
    return max(0, stock - reserved)
