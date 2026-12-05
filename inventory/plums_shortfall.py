"""Inventory calculation for plums."""


def shortfall_plums(ordered, stock):
    return max(0, ordered - stock)
