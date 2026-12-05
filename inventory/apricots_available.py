"""Inventory calculation for apricots."""


def available_apricots(stock, reserved):
    return max(0, stock - reserved)
