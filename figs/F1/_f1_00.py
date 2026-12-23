"""F1, the front and back matter. The names of the chapters and parts, the uses between them, and the scales of the papers."""

import math

PARTS = [("Quantities", [1, 2, 3]), ("Change", [4, 5, 6, 7]), ("Shape and vibration", [8, 9, 10]),
         ("Chance and computing", [11, 12, 13])]
TITLES = {1: "Numbers with Units", 2: "Powers and Logarithms", 3: "Balancing as Algebra", 4: "Slopes", 5: "Areas",
          6: "Many Variables", 7: "Rate Equations", 8: "Vectors", 9: "Matrices and Eigenvalues",
          10: "Waves and Complex Numbers", 11: "Counting and Chance", 12: "Approximation", 13: "When Algebra Fails"}
assert [n for _, chs in PARTS for n in chs] == list(range(1, 14)) == sorted(TITLES)

# What a chapter needs so much that it cannot be read before it (docs/plan/volumes/F1.md, section 3). The written Chapter 13
# also leans on the walk and on the chain of Chapter 7.
NEEDS = {5: [4], 6: [4], 7: [4, 5], 9: [3, 7, 8], 13: [4, 7]}

DECADE_MARKS = [1 + k / 10 for k in range(10)] + [2 + k / 5 for k in range(5)] + [3 + k / 5 for k in range(5)] \
    + [4 + k / 5 for k in range(5)] + [5 + k / 2 for k in range(10)]


def places(decades: int) -> list[tuple[float, float]]:
    """The lines of a logarithmic scale over some decades: (the length from the start in decades, the number)."""
    out = [(d + math.log10(m), m * 10**d) for d in range(decades) for m in DECADE_MARKS]
    return [*out, (float(decades), 10.0**decades)]


for at, number in places(3):
    assert abs(10**at - number) < 1e-9 * number
