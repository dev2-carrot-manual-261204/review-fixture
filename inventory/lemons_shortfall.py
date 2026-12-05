"""Inventory calculation for lemons."""


def shortfall_lemons(ordered, stock):
    return max(0, ordered - stock)
