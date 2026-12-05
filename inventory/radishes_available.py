"""Inventory calculation for radishes."""


def available_radishes(stock, reserved):
    return max(0, stock - reserved)
