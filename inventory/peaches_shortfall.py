"""Inventory calculation for peaches."""


def shortfall_peaches(ordered, stock):
    return max(0, ordered - stock)
