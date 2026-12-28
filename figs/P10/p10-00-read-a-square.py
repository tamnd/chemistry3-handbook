"""P10, How to use this book, fig:p10-read-a-square. Potassium-40 among its neighbours, and the four moves on the map."""

from _p10_00 import ALPHA, BETA, CAPTURE, FULL, GAMMA, GREY, INK, figure, lines, page, rect, rows_of, tint, way, words

H = 2.85
GROUND = {(int(r["z"]), int(r["n"])): r for r in rows_of("ground-states", "ground-states.csv")}
NAMES = {17: "Cl", 18: "Ar", 19: "K", 20: "Ca"}
S, X0, Y0 = 1.3, 1.15, 1.35


def at(z, n):
    return X0 + S * (n - 19 + 0.5), Y0 + S * (z - 17 + 0.5)


INKS = {"B-": BETA, "EC": CAPTURE, "EC+B+": CAPTURE}
assert GROUND[19, 21]["way_1"] == "B-" and GROUND[19, 21]["way_2"] == "EC+B+" and GROUND[19, 21]["percent_1"] == "89.28"
assert GROUND[20, 20]["half_life"] == GROUND[18, 22]["half_life"] == "STABLE"


@figure("p10-00-read-a-square", size=(FULL, H), aspect="auto", kind="map",
        alt="A piece of the map of nuclei with 17 to 20 protons upward and 19 to 22 neutrons to the right. Dark squares last. Potassium-40 stands at 19 and 21 with its two colours, blue and violet. "
            "A blue arrow goes one up and one to the left to calcium-40, a violet arrow one down and one to the right to argon-40. A dashed yellow arrow goes two down and two to the left: "
            "an alpha decay would go there, but potassium-40 does not do it. On the right a list explains the parts of the square and the four moves.")
def draw(c):
    page(c, FULL, H)
    for (z, n), row in GROUND.items():
        if z not in NAMES or not 19 <= n <= 22:
            continue
        x, y = at(z, n)
        stable = row["half_life"] == "STABLE"
        ink = INK if stable else INKS[row["way_1"]]
        rect(c, x - S / 2, y - S / 2, x + S / 2, y + S / 2, color="white", fill=ink if stable else tint(ink, 0.78), width=1.6)
        if (z, n) == (19, 21):
            c.polygon([(x - S / 2, y - S / 2), (x + S / 2, y - S / 2), (x + S / 2, y + S / 2)], fill=tint(CAPTURE, 0.6), color=None)
        dx, dy = {(19, 21): (0, 0.32), (18, 20): (0.12, -0.44)}.get((z, n), (0, 0))
        words(c, x + dx, y + dy, f"{NAMES[z]}-{z + n}", color="white" if stable else INK)
    x, y = at(19, 21)
    rect(c, x - S / 2, y - S / 2, x + S / 2, y + S / 2, color=INK, width=2.0)
    way(c, (x - 0.35, y + 0.45), (x - S + 0.42, y + S - 0.38), color="white", width=5.0)
    way(c, (x - 0.35, y + 0.45), (x - S + 0.42, y + S - 0.38), color=BETA, width=2.4)
    way(c, (x + 0.42, y - 0.35), (x + S - 0.42, y - S + 0.4), color="white", width=5.0)
    way(c, (x + 0.42, y - 0.35), (x + S - 0.42, y - S + 0.4), color=CAPTURE, width=2.4)
    way(c, (x - 0.35, y - 0.25), (x - 2 * S + 0.3, y - 2 * S + 0.42), color="white", width=4.4)
    way(c, (x - 0.35, y - 0.25), (x - 2 * S + 0.3, y - 2 * S + 0.42), color=ALPHA, width=2.0, dash="dashed")
    for n in range(19, 23):
        words(c, at(17, n)[0], Y0 - 0.3, str(n), color=GREY)
    for z in range(17, 21):
        words(c, X0 - 0.3, at(z, 19)[1], str(z), color=GREY)
    words(c, X0 + 2 * S, Y0 - 0.8, "neutrons")
    words(c, 0.3, Y0 + 4 * S + 0.25, "protons", pos="right")
    a = 7.15
    words(c, a, 6.75, r"\textbf{the square}", pos="right")
    lines(c, a, 6.27, ("K-40: 19 protons and 21 neutrons, 40 together", "half-life 1.25 billion years", "two colours: it goes two ways"))
    words(c, a, 4.55, r"\textbf{the four moves}", pos="right")
    for k, (ink, sign, t) in enumerate(((BETA, r"$\beta^-$", "one up, one left: 89 of 100"), (CAPTURE, r"$\varepsilon$", "one down, one right: 11 of 100"), (ALPHA, r"$\alpha$", "two down, two left: not from K-40"), (GAMMA, r"$\gamma$", "no move, only energy goes"))):
        words(c, a + 0.2, 4.07 - 0.48 * k, sign, color=ink)
        words(c, a + 0.6, 4.07 - 0.48 * k, t, pos="right")
    rect(c, a, 1.72, a + 0.35, 2.07, color=INK, fill=INK)
    words(c, a + 0.6, 1.9, "a dark square lasts", pos="right")
