"""Inventory calculation for pumpkins."""


def shortfall_pumpkins(ordered, stock):
    return max(0, ordered - stock)
