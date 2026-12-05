"""Inventory calculation for limes."""


def shortfall_limes(ordered, stock):
    return max(0, ordered - stock)
