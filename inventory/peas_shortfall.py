"""Inventory calculation for peas."""


def shortfall_peas(ordered, stock):
    return max(0, ordered - stock)
