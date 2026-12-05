"""Inventory calculation for figs."""


def shortfall_figs(ordered, stock):
    return max(0, ordered - stock)
