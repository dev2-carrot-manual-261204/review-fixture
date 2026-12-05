"""Inventory calculation for carrots."""


def available_carrots(stock, reserved):
    return max(0, stock - reserved)
