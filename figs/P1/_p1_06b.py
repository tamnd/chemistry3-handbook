"""Shared by the figures of P1, Section 6.2: an electron in a room between two hard walls."""

from _p1_06 import H, ME, QE


def box(j, length):
    """The energy in eV of an electron in a room of this length in nm, with j half waves."""
    return j * j * (H / (length * 1e-9)) ** 2 / (8 * ME) / QE


assert [round(box(j, 1), 3) for j in (1, 2, 3)] == [0.376, 1.504, 3.384] and round(box(1, 0.1), 1) == 37.6
assert abs(0.5 * ME * (H / (ME * 2e-9)) ** 2 / QE - box(1, 1)) < 1e-9        # the same from the wavelength and the speed

TEAL, BROWN = "#0F6868", "#B3471B"
