"""Inventory calculation for radishes."""


def shortfall_radishes(ordered, stock):
    return max(0, ordered - stock)
