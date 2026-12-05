"""Inventory calculation for walnuts."""


def available_walnuts(stock, reserved):
    return max(0, stock - reserved)
