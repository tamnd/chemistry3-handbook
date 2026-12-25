"""B2, Chapter 12: the check with a dark photosystem II."""

from _b2_12 import ELECTRON, GREY, arrow, bow, ladder, lift, lines, page, station, words

from chb.figlib import FULL, figure

H = 3.3


@figure("b2-12-check-z", size=(FULL, H), aspect="auto", kind="graph",
        alt="The Z with a grey dashed line in place of its first lift. Only the second lift has light. Four steps have numbers: 1 water is split, 2 H+ is lifted into the sac, "
            "3 NADPH is made, 4 the wheel makes ATP. An arrow leads from ferredoxin back to plastoquinone.")
def check(c):
    page(c, FULL, H)
    at = ladder(c, (1.35, 1.35, 13.2, 7.9))
    way = ("water", "hole2", "lifted2", "quinone", "plastocyanin", "hole1", "lifted1", "ferredoxin", "nadph")
    p = {n: at(n) for n in way}
    words(c, 1.5, 8.15, "volts", "mutedtext", "right")
    for n in way:
        station(c, p[n], n == "quinone", GREY if n in ("water", "hole2", "lifted2") else ELECTRON)
    lift(c, p["hole2"], p["lifted2"], on=False)
    lift(c, p["hole1"], p["lifted1"])
    for a, b in (("water", "hole2"), ("lifted2", "quinone"), ("quinone", "plastocyanin"), ("plastocyanin", "hole1"), ("lifted1", "ferredoxin"), ("ferredoxin", "nadph")):
        (x0, y0), (x1, y1) = p[a], p[b]
        arrow(c, (x0 + 0.34, y0 - 0.03), (x1 - 0.34 + (0.12 if b.startswith("hole") else 0), y1 + 0.1), GREY, 1.0)
    (x0, y0), (x1, y1) = p["ferredoxin"], p["quinone"]
    bow(c, (x0 - 0.36, y0 - 0.02), (x1 + 0.15, y1 + 0.12), -0.35, GREY, 1.0)
    lines(c, p["hole2"][0] + 0.2, 6.9, ["no light here"], GREY, "right")
    words(c, p["lifted1"][0] - 0.2, p["lifted1"][1] - 0.35, "light", "#B91C1C", "left")

    def number(x, y, n):
        c.circle((x, y), 0.25, fill="#FFF7E0", color="ink", width=1.1)
        c.text((x, y), str(n), gap=0)

    number(p["water"][0], p["water"][1] + 0.45, 1)
    number(0.5 * (p["quinone"][0] + p["plastocyanin"][0]) + 0.35, 0.5 * (p["quinone"][1] + p["plastocyanin"][1]) + 0.35, 2)
    number(p["nadph"][0], p["nadph"][1] - 0.45, 3)
    for k, t in enumerate(("1  water is split", "2  H⁺ goes into the sac", "3  NADPH is made", "4  the wheel makes ATP")):
        words(c, 0.2 + (0.0, 3.0, 6.75, 9.75)[k], 0.5, t, pos="right")
