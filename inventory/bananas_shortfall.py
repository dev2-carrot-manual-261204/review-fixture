"""Inventory calculation for bananas."""


def shortfall_bananas(ordered, stock):
    return max(0, ordered - stock)
