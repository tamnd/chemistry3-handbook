"""O1, Chapter 8, fig:sub-three-roles. Five exchanges at carbon: who brings a pair, and who goes away with one."""

from _o1_08 import IN, OUT, page, pieces, tint, way, words

from chb.figlib import FULL, figure
from chb.figlib.particles import conserved

B, G, K = IN, OUT, "ink"
ROWS = [
    ([(r"\mathrm{HO}", B), ":", (r"{}^{-}", B)], [(r"\mathrm{CH_3}", K), "-", (r"\mathrm{Cl}", G)],
     [(r"\mathrm{HO}", B), "-", (r"\mathrm{CH_3}", K)], [":", (r"\mathrm{Cl^{-}}", G)]),
    ([(r"\mathrm{I}", B), ":", (r"{}^{-}", B)], [(r"\mathrm{R}", K), "-", (r"\mathrm{I}", G)],
     [(r"\mathrm{I}", B), "-", (r"\mathrm{R}", K)], [":", (r"\mathrm{I^{-}}", G)]),
    ([(r"\mathrm{H_3N}", B), ":"], [(r"\mathrm{CH_3}", K), "-", (r"\mathrm{Br}", G)],
     [(r"\mathrm{H_3N^{+}}", B), "-", (r"\mathrm{CH_3}", K)], [":", (r"\mathrm{Br^{-}}", G)]),
    ([(r"\mathrm{NC}", B), ":", (r"{}^{-}", B)], [(r"\mathrm{CH_3CH_2}", K), "-", (r"\mathrm{I}", G)],
     [(r"\mathrm{NC}", B), "-", (r"\mathrm{CH_2CH_3}", K)], [":", (r"\mathrm{I^{-}}", G)]),
    ([(r"\mathrm{HO}", B), ":", (r"{}^{-}", B)], [(r"\mathrm{CH_3}", K), "-", (r"\mathrm{S^{+}(CH_3)_2}", G)],
     [(r"\mathrm{HO}", B), "-", (r"\mathrm{CH_3}", K)], [":", (r"\mathrm{S(CH_3)_2}", G)]),
]
for left, right in (({"OH-": 1, "CH3Cl": 1}, {"CH3OH": 1, "Cl-": 1}), ({"I-": 1, "C8H17I": 1}, {"C8H17I": 1, "I-": 1}),
                    ({"NH3": 1, "CH3Br": 1}, {"CH3NH3+": 1, "Br-": 1}), ({"CN-": 1, "C2H5I": 1}, {"C2H5CN": 1, "I-": 1}),
                    ({"OH-": 1, "C3H9S+": 1}, {"CH3OH": 1, "C2H6S": 1})):
    conserved(left, right)


@figure("o1-08-three-roles", size=(FULL, 2.75), kind="drawing",
        alt="A table with five reactions. The columns: comes in, meets, new molecule, goes. Hydroxide with chloromethane gives methanol, and chloride "
            "goes. Iodide with R-I gives I-R, and iodide goes. Ammonia with bromomethane gives methylammonium, and bromide goes. Cyanide with "
            "iodoethane gives a nitrile, and iodide goes. Hydroxide with the trimethylsulfonium ion gives methanol, and dimethyl sulfide goes. "
            "What comes in is blue and has a pair of dots, and what goes is brown and has a pair of dots.")
def three_roles(c):
    page(c, FULL, 2.75)
    xs, top, high = (0.35, 2.9, 7.6, 11.0), 6.05, 1.05
    c.rounded_rect(0.1, 0.35, 2.2, 6.75, 0.12, fill=tint(IN, 0.92), color=None)
    c.rounded_rect(10.75, 0.35, 13.36, 6.75, 0.12, fill=tint(OUT, 0.9), color=None)
    for x, t, colour in zip(xs, ("comes in", "meets", "new molecule", "goes"), (IN, "ink", "ink", OUT), strict=True):
        words(c, x, 6.4, t, colour, "right")
    c.segment((0.1, top), (13.36, top), color="muted", width=0.8)
    for k, row in enumerate(ROWS):
        y = top - (k + 0.5) * high - 0.05
        for x, parts in zip(xs, row, strict=True):
            pieces(c, x, y, parts)
        words(c, 2.45, y, "+")
        way(c, 6.15, y, 1.0)
        words(c, 10.35, y, "+")
        if k:
            c.segment((0.1, y + high / 2), (13.36, y + high / 2), color="light", width=0.6)
