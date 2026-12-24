"""O3, Chapter 7, fig:ham-ten-acids. Ten benzoic acids and benzoic acid itself on a line of their constants, meta above and para below."""

from _o3_07 import FULL, META, PARA, figure, lg, name, page, say
from _o3_numbers import ACIDS


@figure("o3-07-ten-acids-in-order", size=(FULL, 1.95), aspect="auto", kind="graph",
        alt="A line of acid constants times 100000 with marks at 2, 5, 10, 20 and 50. Benzoic acid stands at 6.27. Meta guests above the line: "
            "CH3 at 5.35, OCH3 at 8.17, F at 13.6, Cl at 14.8, NO2 at 32.1. Para guests below it: OCH3 at 3.38, CH3 at 4.24, F at 7.22, "
            "Cl at 10.5, NO2 at 37.0. The left end is the weaker acid and the right end the stronger acid.")
def ten_acids(c):
    page(c, FULL, 1.95)
    x0, x1, y = 0.7, 12.9, 2.45
    at = lambda v: x0 + (x1 - x0) * lg(v / 2) / lg(50 / 2)
    c.segment((x0, y), (x1, y), color="ink", width=1.2)
    for v in (2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40, 50):
        big = v in (2, 5, 10, 20, 50)
        c.segment((at(v), y - (0.12 if big else 0.07)), (at(v), y + (0.12 if big else 0.07)), color="ink", width=1.0 if big else 0.6)
        if big:
            say(c, at(v), 0.95, str(v), "mutedtext")
    say(c, (x0 + x1) / 2, 0.35, r"$10^5 K_\mathrm{a}$ in water at 25 °C", "mutedtext")
    high = {"CH3": 0.75, "OCH3": 0.75, "F": 1.25, "Cl": 0.7, "NO2": 0.75}
    for guest, pair in ACIDS.items():
        if guest == "H":
            continue
        for place, v, s, colour in (("m", pair[0], 1, META), ("p", pair[1], -1, PARA)):
            d = high[guest] if s > 0 else 0.75
            c.segment((at(v), y), (at(v), y + s * d), color=colour, width=0.8)
            c.circle((at(v), y), 0.09, fill=colour, color=colour, width=0.6)
            aside = {("p", "OCH3"): -0.25, ("p", "CH3"): 0.25, ("m", "F"): -0.15, ("m", "Cl"): 0.2}.get((place, guest), 0)
            say(c, at(v) + aside, y + s * (d + 0.23), name(place, guest))
    v = ACIDS["H"][0]
    c.segment((at(v), y - 0.35), (at(v), y + 1.45), color="ink", width=1.6)
    say(c, at(v), y + 1.7, "benzoic acid")
    say(c, x0 - 0.4, 4.6, "weaker acid", "mutedtext", "right")
    say(c, x1 + 0.4, 4.6, "stronger acid", "mutedtext", "left")
