"""B2, Chapter 12: the Z. The still picture of the moving figure ride-the-z."""

from _b2_12 import ELECTRON, RED, arrow, ladder, lift, lines, page, station, words

from chb.figlib import FULL, figure

H = 3.55


@figure("b2-12-letter-z", size=(FULL, H), aspect="auto", kind="graph",
        alt="A ladder of potentials in volts with the negative end above. From water at +0.82 V an electron falls to a hole at +1.25 V. A photon lifts it to -0.57 V. It falls over "
            "plastoquinone and plastocyanin to a second hole at +0.57 V. A second photon lifts it to -1.2 V. It falls over ferredoxin to NADPH at -0.32 V.")
def z(c):
    page(c, FULL, H)
    at = ladder(c, (1.35, 0.35, 13.2, 8.3))
    words(c, 1.5, 8.65, "volts: the giver is stronger above", "mutedtext", "right")
    way = ("water", "hole2", "lifted2", "quinone", "plastocyanin", "hole1", "lifted1", "ferredoxin", "nadph")
    p = {n: at(n) for n in way}
    for n in way:
        station(c, p[n], n == "quinone")
    lift(c, p["hole2"], p["lifted2"])
    lift(c, p["hole1"], p["lifted1"])
    for a, b in (("water", "hole2"), ("lifted2", "quinone"), ("quinone", "plastocyanin"), ("plastocyanin", "hole1"), ("lifted1", "ferredoxin"), ("ferredoxin", "nadph")):
        (x0, y0), (x1, y1) = p[a], p[b]
        s = 0.34
        arrow(c, (x0 + s, y0 - 0.03), (x1 - s + (0.12 if b.startswith("hole") else 0), y1 + 0.1), ELECTRON, 1.2)
    words(c, p["water"][0] - 0.3, p["water"][1] + 0.32, "water", pos="right")
    words(c, p["hole2"][0] + 0.42, p["hole2"][1], "the hole in P680", pos="right")
    words(c, p["hole2"][0] + 0.15, 0.5 * (p["hole2"][1] + p["lifted2"][1]) + 0.6, "first photon", RED, "right")
    words(c, p["quinone"][0] + 0.38, p["quinone"][1] + 0.1, "plastoquinone", pos="right")
    words(c, p["plastocyanin"][0] - 0.38, p["plastocyanin"][1] - 0.12, "plastocyanin", pos="left")
    words(c, p["hole1"][0] + 0.42, p["hole1"][1], "the hole in P700", pos="right")
    words(c, p["hole1"][0] + 0.15, 0.5 * (p["hole1"][1] + p["lifted1"][1]) - 0.6, "second photon", RED, "right")
    words(c, p["ferredoxin"][0] + 0.05, p["ferredoxin"][1] + 0.35, "ferredoxin", pos="right")
    words(c, p["nadph"][0], p["nadph"][1] - 0.35, "NADPH")
    lines(c, 9.6, 1.2, ["one electron, two lifts"], "mutedtext")
