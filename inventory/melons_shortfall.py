"""Inventory calculation for melons."""


def shortfall_melons(ordered, stock):
    return max(0, ordered - stock)
