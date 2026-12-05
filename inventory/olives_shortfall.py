"""Inventory calculation for olives."""


def shortfall_olives(ordered, stock):
    return max(0, ordered - stock)
