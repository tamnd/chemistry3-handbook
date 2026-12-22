"""Shared by the figures of P1, Chapter 8, Section 8.3: the prices of the later electrons of Na, Mg, Al and Si.

Ionization energies in eV, one after the other: NIST Atomic Spectra Database, version 5.12, read on 2026-12-22.
"""

LADDER = {
    "Na": (5.1391, 47.2864, 71.62, 98.936, 138.404, 172.23, 208.504, 264.192, 299.856, 1465.0992, 1648.7023),
    "Mg": (7.6462, 15.0353, 80.1436, 109.2654, 141.33, 186.76, 225.02, 265.924, 327.99, 367.489, 1761.8049, 1962.6639),
    "Al": (5.9858, 18.8285, 28.4476, 119.9924, 153.8252, 190.49, 241.76, 284.64, 330.21, 398.65, 442.005, 2085.9769, 2304.1404),
    "Si": (8.1517, 16.3458, 33.493, 45.1418, 166.767, 205.279, 246.57, 303.59, 351.28, 401.38, 476.273, 523.415, 2437.6581,
           2673.178),
}
OUTER = {"Na": 1, "Mg": 2, "Al": 3, "Si": 4}
for _s, _es in LADDER.items():          # the largest jump in the first half comes after the outer shell
    _jumps = [b / a for a, b in zip(_es, _es[1:], strict=False)][:8]
    assert _jumps.index(max(_jumps)) + 1 == OUTER[_s]
# the last electron of sodium and of magnesium is alone with the nucleus: 13.606 eV times Z squared, to 0.2 percent
assert abs(LADDER["Na"][-1] / (13.605693 * 121) - 1) < 0.002 and abs(LADDER["Mg"][-1] / (13.605693 * 144) - 1) < 0.002
