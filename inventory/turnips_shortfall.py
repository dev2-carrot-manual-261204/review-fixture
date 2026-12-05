"""Inventory calculation for turnips."""


def shortfall_turnips(ordered, stock):
    return max(0, ordered - stock)
