"""Inventory calculation for tomatoes."""


def shortfall_tomatoes(ordered, stock):
    return max(0, ordered - stock)
