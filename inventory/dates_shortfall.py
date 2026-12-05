"""Inventory calculation for dates."""


def shortfall_dates(ordered, stock):
    return max(0, ordered - stock)
