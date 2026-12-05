"""Inventory calculation for turnips."""


def available_turnips(stock, reserved):
    return max(0, stock - reserved)
