"""Inventory calculation for pears."""


def shortfall_pears(ordered, stock):
    return max(0, ordered - stock)
