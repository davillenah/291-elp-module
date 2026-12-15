"""Least section of a protective conductor. Pure; sections in mm2, currents in A, times in s.

Two criteria, both of AEA 90364-7-771: the section by the line section (Table 771.18.III; when the protective conductor
is of another material, times k1/k2, Table 771-C.II), and the adiabatic check S >= sqrt(I^2 t) / k (771-C.3.1.1). The
section kept is the larger, raised to the next standard size.
"""
import math


def by_line(line_mm2, steps, k_ratio):
    """Section by the line section: ``steps`` are (largest line section or None, rule) with rule "S", "S/2" or a number."""
    for limit, rule in steps:
        if limit is None or line_mm2 <= limit:
            value = line_mm2 if rule == "S" else line_mm2 / 2 if rule == "S/2" else float(rule)
            return value * k_ratio
    raise ValueError("the steps of the table do not close")


def adiabatic(fault_a, time_s, k):
    return math.sqrt(fault_a * fault_a * time_s) / k


def next_size(value, sizes):
    """The least standard size not under ``value``; None when the list stops short."""
    return next((s for s in sorted(sizes) if s >= value - 1e-9), None)
