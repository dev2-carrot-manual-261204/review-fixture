"""Inventory calculation for apples."""


def shortfall_apples(ordered, stock):
    return max(0, ordered - stock)
