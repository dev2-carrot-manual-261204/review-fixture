"""Inventory calculation for squash."""


def shortfall_squash(ordered, stock):
    return max(0, ordered - stock)
