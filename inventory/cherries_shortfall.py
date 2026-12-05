"""Inventory calculation for cherries."""


def shortfall_cherries(ordered, stock):
    return max(0, ordered - stock)
