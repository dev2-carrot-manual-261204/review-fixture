"""Inventory calculation for berries."""


def shortfall_berries(ordered, stock):
    return max(0, ordered - stock)
