"""Inventory calculation for apricots."""


def shortfall_apricots(ordered, stock):
    return max(0, ordered - stock)
