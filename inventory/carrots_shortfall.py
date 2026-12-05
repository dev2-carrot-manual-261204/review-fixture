"""Inventory calculation for carrots."""


def shortfall_carrots(ordered, stock):
    return max(0, ordered - stock)
