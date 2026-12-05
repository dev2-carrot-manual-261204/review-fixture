"""Inventory calculation for grapes."""


def shortfall_grapes(ordered, stock):
    return max(0, ordered - stock)
