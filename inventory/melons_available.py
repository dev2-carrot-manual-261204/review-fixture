"""Inventory calculation for melons."""


def available_melons(stock, reserved):
    return max(0, stock - reserved)
