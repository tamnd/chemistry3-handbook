"""B2, Chapter 12: the ring road of the electron round photosystem I."""

from _b2_12 import ELECTRON, PROTON, RED, arrow, bow, ladder, lift, lines, page, panel, proton, station, words

from chb.figlib import FULL, figure

H = 3.2


@figure("b2-12-ring-road", size=(FULL, H), aspect="auto", kind="graph",
        alt="The upper right part of the Z. A photon lifts an electron at photosystem I to -1.2 V. It falls to ferredoxin, and from there back to plastoquinone, over plastocyanin and into "
            "the hole again. On the way down two H+ go into the sac.")
def road(c):
    page(c, FULL, H)
    at = ladder(c, (1.35, 0.35, 9.0, 7.4))

    def spot(name):
        x, y = at(name)
        u = {"quinone": 0.16, "plastocyanin": 0.36, "hole1": 0.56, "lifted1": 0.56, "ferredoxin": 0.84}[name]
        return 1.35 + u * 7.65, y

    p = {n: spot(n) for n in ("quinone", "plastocyanin", "hole1", "lifted1", "ferredoxin")}
    words(c, 1.5, 7.75, "volts", "mutedtext", "right")
    for n, q in p.items():
        station(c, q, n == "quinone")
    lift(c, p["hole1"], p["lifted1"])
    for a, b in (("quinone", "plastocyanin"), ("plastocyanin", "hole1"), ("lifted1", "ferredoxin")):
        (x0, y0), (x1, y1) = p[a], p[b]
        arrow(c, (x0 + 0.34, y0 - 0.03), (x1 - 0.25, y1 + 0.1), ELECTRON, 1.4)
    (x0, y0), (x1, y1) = p["ferredoxin"], p["quinone"]
    bow(c, (x0 - 0.36, y0 - 0.02), (x1 + 0.1, y1 + 0.12), -0.5, ELECTRON, 2.2)
    words(c, p["quinone"][0] + 0.4, p["quinone"][1] + 0.06, "plastoquinone", pos="right")
    words(c, p["plastocyanin"][0] - 0.1, p["plastocyanin"][1] - 0.35, "plastocyanin")
    words(c, p["hole1"][0], p["hole1"][1] - 0.35, "photosystem I")
    words(c, p["lifted1"][0] - 0.2, p["lifted1"][1] - 1.0, "one photon", RED, "left")
    words(c, p["ferredoxin"][0] - 0.1, p["ferredoxin"][1] - 0.4, "ferredoxin")
    words(c, 3.2, 5.25, "the way back", ELECTRON)
    m = (0.5 * (p["quinone"][0] + p["plastocyanin"][0]) + 0.1, 0.5 * (p["quinone"][1] + p["plastocyanin"][1]))
    for k in range(2):
        proton(c, m[0] + 0.7 + 0.32 * k, m[1] + 0.05)
    panel(c, 9.5, 1.2, 13.3, 6.9, PROTON, 0.96)
    lines(c, 11.4, 6.1, ["one time round", "for one electron"])
    lines(c, 11.4, 4.75, ["1 photon"], RED)
    lines(c, 11.4, 4.05, ["2 H⁺ into the sac"], PROTON)
    lines(c, 11.4, 2.65, ["no water split", "no O₂", "no NADPH"], "mutedtext")
