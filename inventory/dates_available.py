"""Inventory calculation for dates."""


def available_dates(stock, reserved):
    return max(0, stock - reserved)
