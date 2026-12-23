"""A2, Chapter 10, fig:crs-whole-way. The computed HMBC map of an ester C6H12O2, for a problem."""

from _a2_10 import FULL, HMBC, Axis, Signal, carbon_side, comb, figure, frame, page, spots

P = {"a": 3.85, "b": 2.05, "c": 1.93, "d": 0.93}
C = {"A": 171.1, "B": 70.6, "C": 27.7, "D": 20.9, "E": 19.1}
SEEN = {"a": "ACE", "b": "A", "c": "BE", "d": "BCE"}


@figure("a2-10-problem-c6-ester", size=(FULL, 3.2), aspect="auto", kind="spectrum",
        alt="A computed HMBC map. Proton a at 3.85 has spots with the carbon lines A 171.1, C 27.7 and E 19.1; b at 2.05 with A only; c at 1.93 with B 70.6 and E; "
            "d at 0.93 with B, C and E.")
def ester(c):
    page(c, FULL, 3.2)
    across, down = Axis([(4.1, 3.6, 1.3, 4.0), (2.3, 0.7, 4.35, 12.5)]), Axis([(16, 31, 6.75, 4.2), (67, 74, 3.95, 2.75), (168, 174, 2.5, 1.35)])
    frame(c, across, down, (4, 3.8, 2, 1.5, 1), (20, 25, 30, 70, 170))
    signals = [Signal(3.85, 2, ((6.7, 1),)), Signal(2.05, 3), Signal(1.93, 1, ((6.7, 8),)), Signal(0.93, 6, ((6.7, 1),))]
    comb(c, across, 6.82, 0.85, signals, "abcd")
    carbon_side(c, down, 1.22, C)
    for p, seen in SEEN.items():
        spots(c, across, down, [(P[p], C[n]) for n in seen], HMBC, 0.13)
