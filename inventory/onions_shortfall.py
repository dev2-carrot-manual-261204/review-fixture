"""Inventory calculation for onions."""


def shortfall_onions(ordered, stock):
    return max(0, ordered - stock)
