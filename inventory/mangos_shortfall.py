"""Inventory calculation for mangos."""


def shortfall_mangos(ordered, stock):
    return max(0, ordered - stock)
