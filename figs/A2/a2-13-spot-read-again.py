"""A2, Chapter 13, fig:wrg-spots. Eleven places of the HMBC map of aquatolide, sorted by the structure that expects them."""

from _a2_13 import A, B, FULL, STRUT, figure, page


@figure("a2-13-spot-read-again", size=(FULL, 2.15), aspect="auto", kind="spectrum",
        alt="Two groups of places. Upper group, three bonds in the new structure and four in the old one: H1 to C9 empty, H2 to C8, "
            "H4 to C10 twice, H9 to C1 and H10 to C4 filled, H10 to C12 empty. Lower group, three bonds in the old structure and four in "
            "the new one: H4 to C9 empty twice, H9 to C4 empty, H9 to C12 filled.")
def spot_read_again(c):
    page(c, FULL, 2.15)
    ink = "#C2410C"
    groups = ((4.1, "the new structure expects a spot, the old one does not", A,
               (("H1", "C9", 0), ("H2", "C8", 1), ("H4a", "C10", 1), ("H4b", "C10", 1), ("H9", "C1", 1), ("H10", "C4", 1), ("H10", "C12", 0))),
              (1.35, "the old structure expects a spot, the new one does not", B, (("H4a", "C9", 0), ("H4b", "C9", 0), ("H9", "C4", 0), ("H9", "C12", 1))))
    for y, words, tone, places in groups:
        c.text((0.1, y + 0.95), STRUT + words, pos="right", gap=0, color=tone)
        for k, (h, carbon, seen) in enumerate(places):
            x = 1.0 + 1.85 * k
            c.circle((x, y), 0.2, color=ink, width=1.8, fill=ink if seen else "white")
            c.text((x, y - 0.55), STRUT + f"{h}, {carbon}")
    c.circle((9.4, 1.35), 0.14, color=ink, width=1.6, fill=ink)
    c.text((9.7, 1.35), STRUT + "seen", pos="right", gap=0)
    c.circle((11.2, 1.35), 0.14, color=ink, width=1.6, fill="white")
    c.text((11.5, 1.35), STRUT + "not seen", pos="right", gap=0)
