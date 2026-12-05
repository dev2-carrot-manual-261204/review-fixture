"""Inventory calculation for oranges."""


def shortfall_oranges(ordered, stock):
    return max(0, ordered - stock)
