"""P10, Chapter 13: the opening, the chapter in three views, a sugar and its double, and where the double collects."""

from _p10_pet import (BACK, BAD, BODY, DARK, FILL, FLUOR, FULL, GAMMA, GOOD, GREY, INK, LABEL, MARK, MOTHER, OXY, PALE, SHINE, Plot, W, body, bold, card, cross, ellipse, figure,
                      lines, math, organs, page, rect, ring, says, seat, spot, tint, way, wave, words)

GLUCOSE = "#0F6868"


def flat(c, x, y, s, second="OH", sixth=None):
    """A sugar with six carbon atoms as a flat ring, with the numbers of glucose. `second` is what sits below carbon 2."""
    at = {"O": (0.5, 0.56), 1: (1.0, 0.0), 2: (0.5, -0.56), 3: (-0.5, -0.56), 4: (-1.0, 0.0), 5: (-0.5, 0.56)}
    p = {k: (x + s * u, y + s * v) for k, (u, v) in at.items()}
    ink = {"OH": OXY, "F": FLUOR}
    order = [5, "O", 1, 2, 3, 4, 5]
    for a, b in zip(order, order[1:], strict=False):
        front = {a, b} <= {1, 2, 3, 4}
        c.segment(p[a], p[b], color="ink", width=2.6 if front else 1.1)
    c.circle(p["O"], 0.17, color=None, fill="white", layer=MARK)
    c.label(p["O"], r"\mathrm{O}", pos="center", color=OXY)
    d = 0.62 * s
    for k, up, group in ((1, 1, "OH"), (2, -1, second), (3, 1, "OH"), (4, -1, "OH"), (5, 1, "CH2OH")):
        q = (p[k][0], p[k][1] + up * d)
        c.segment(p[k], (q[0], q[1] - up * 0.2), color=FLUOR if group == "F" else "ink", width=1.8 if group == "F" else 1.0)
        if group == "CH2OH":
            text = r"\mathrm{CH_2OH}" if sixth is None else r"\mathrm{CH_2O}"
            c.label((q[0] + (0.0 if sixth is None else -0.05), q[1]), text, pos="center")
            if sixth:
                c.circle((q[0] - 0.88, q[1]), 0.27, color=GAMMA, fill=tint("#7C3AED", 0.7), width=1.0, layer=FILL)
                c.label((q[0] - 0.88, q[1]), r"\mathrm{P}", pos="center")
        else:
            if group == "F":
                c.circle(q, 0.27, color=FLUOR, fill=tint(FLUOR, 0.8), width=1.2, layer=FILL)
            c.label(q, r"\mathrm{%s}" % group, pos="center", color=ink[group])
    return p


def door(c, x, y, h=1.1, open_=True):
    """A door in the wall at x: two leaves."""
    for s in (-1, 1):
        c.rounded_rect(x - 0.19, y + s * h / 2 - 0.16, x + 0.19, y + s * h / 2 + 0.16, 0.06, color=GLUCOSE, fill=tint(GLUCOSE, 0.5), width=1.2, layer=MARK)


def hexagon(c, x, y, r=0.3, mark=True, phosphate=False):
    """A small sign for the sugar. With `mark` it carries fluorine, with `phosphate` the phosphate group."""
    c.polygon([(x + r * math.cos(math.pi / 3 * k), y + r * math.sin(math.pi / 3 * k)) for k in range(6)], color=GLUCOSE, fill=tint(GLUCOSE, 0.8), width=1.4, layer=MARK)
    if mark:
        c.circle((x + 0.62 * r, y - 0.95 * r), 0.42 * r, color=FLUOR, fill=FLUOR, width=0.6, layer=MARK)
    if phosphate:
        c.circle((x - 0.75 * r, y + 1.05 * r), 0.62 * r, color="#7C3AED", fill=tint("#7C3AED", 0.65), width=1.0, layer=MARK)
        c.label((x - 0.75 * r, y + 1.05 * r), r"\mathrm{P}", pos="center", size="footnotesize")


@figure("p10-13-opening-shining-spot", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Left a person lies on a table that goes through a ring of detectors. Right the picture: on a dark ground the grey shape of a body, with a bright brain, heart, kidneys and bladder, and a small bright spot in the chest with a question mark.")
def opening(c):
    """P10, Chapter 13, fig:pet-opening."""
    page(c, FULL, 2.9)
    x, y = 3.6, 3.9
    c.path([(0.5, 2.62), (7.2, 2.62)], color=GREY, width=4.0)
    rect(c, 1.1, 0.95, 1.7, 2.6, color=GREY, fill=PALE)
    rect(c, 5.8, 0.95, 6.4, 2.6, color=GREY, fill=PALE)
    c.rounded_rect(1.45, 2.75, 5.9, 3.3, 0.27, color=None, fill="#CBD5E1")
    ellipse(c, 6.42, 3.18, 0.42, 0.34, color=None, fill="#CBD5E1")
    c.rounded_rect(3.9, 2.75, 5.95, 3.62, 0.36, color=None, fill="#CBD5E1")
    ellipse(c, x + 0.4, y - 0.5, 1.05, 2.5, color=GREY, fill=None, width=9.0)
    ellipse(c, x + 0.4, y - 0.5, 1.05, 2.5, color="#E5E7EB", fill=None, width=6.0)
    c.rounded_rect(3.95, 2.78, 5.4, 3.6, 0.3, color=None, fill="#CBD5E1", layer=MARK)
    words(c, x + 0.4, 6.65, "a ring of detectors")
    words(c, x + 0.4, 0.5, "nobody shines a light in", color=GREY)
    c.rounded_rect(8.6, 0.8, 12.7, 6.9, 0.2, color=INK, fill=DARK, width=1.0, layer=FILL)
    body(c, 10.65, 0.95, 5.75, fill="#475569", layer=MARK)
    organs(c, 10.65, 0.95, 5.75)
    spot(c, 10.2, 5.12, 0.13, layer=LABEL)
    c.text((9.35, 5.3), r"\textbf{?}", color="white", size="large")
    c.segment((9.5, 5.27), (10.02, 5.14), color="white", width=1.0, layer=LABEL)
    says(c, "drawn by us, no real patient")


@figure("p10-13-three-views-a-shining-sugar", size=(FULL, 2.9), aspect="auto", kind="three-views",
        alt="Three cards. Left, what people see: a body with a bright spot. In the middle, what the molecules do: marked sugars with a phosphate group stay inside a cell. Right, what is written: a nucleus of fluorine-18 becomes oxygen-18 and a positron, and a positron and an electron become two photons.")
def three_views(c):
    """P10, Chapter 13, fig:pet-three-views."""
    page(c, FULL, 2.9)
    for k, head in enumerate(("what people see", "what the molecules do", "what we write")):
        x = 0.1 + 4.5 * k
        card(c, x, 0.3, x + 4.25, 7.1, color=PALE)
        bold(c, x + 2.12, 6.7, head)
    c.rounded_rect(0.9, 0.7, 3.55, 6.25, 0.15, color=INK, fill=DARK, width=0.8)
    body(c, 2.22, 0.85, 5.2, fill="#475569", layer=MARK)
    organs(c, 2.22, 0.85, 5.2)
    spot(c, 1.85, 4.6, 0.13, layer=LABEL)
    c.rounded_rect(5.0, 1.55, 8.5, 5.0, 0.6, color="#B45309", fill="#FEF7ED", width=2.2)
    door(c, 6.75, 5.0, 0.0)
    for u, v in ((5.6, 4.2), (7.1, 4.1), (8.0, 3.4), (5.9, 2.9), (7.0, 2.4), (8.0, 2.1)):
        hexagon(c, u, v, 0.27, phosphate=True)
    hexagon(c, 5.6, 5.75, 0.27)
    hexagon(c, 7.5, 5.85, 0.27)
    way(c, (6.75, 5.75), (6.75, 4.5), color=GREY)
    words(c, 6.72, 1.1, "in, and not out again")
    words(c, 11.2, 5.75, "the nucleus", color=GREY)
    c.label((11.2, 5.15), r"^{18}_{\ 9}\mathrm{F} \to {}^{18}_{\ 8}\mathrm{O} + \mathrm{e}^{+}", pos="center")
    words(c, 11.2, 4.4, "then the two meet", color=GREY)
    c.label((11.2, 3.8), r"\mathrm{e}^{+} + \mathrm{e}^{-} \to 2\,\gamma", pos="center")
    wave(c, (11.2, 2.3), (9.5, 1.75))
    wave(c, (11.2, 2.3), (12.9, 2.85))
    c.circle((11.2, 2.3), 0.12, color=INK, fill=SHINE, layer=MARK)
    words(c, 11.2, 1.1, "511 keV on each side")


@figure("p10-13-form-or-work", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Two bodies of the same shape. The left one shows its bones in pale lines under the question how is it built. The right one shows bright places at the brain, heart, kidneys and bladder under the question what is it doing.")
def form_or_work(c):
    """P10, Chapter 13, fig:pet-form-or-work."""
    page(c, FULL, 2.9)
    for x, head, sub in ((3.4, "How is it built?", "a shadow of what stops X-rays"), (10.0, "What does it do?", "a count of where the sugar went")):
        c.rounded_rect(x - 1.9, 0.95, x + 1.9, 6.45, 0.15, color=INK, fill=DARK, width=0.8)
        body(c, x, 1.05, 5.25, fill="#475569" if x > 5 else "#334155", layer=MARK)
        bold(c, x, 6.85, head)
        words(c, x, 0.55, sub, color=GREY)
    k, x, y = 0.525, 3.4, 1.05
    bone = "#E2E8F0"
    ellipse(c, x, y + 9.3 * k, 0.42 * k, 0.55 * k, color=bone, fill=None, width=1.6, layer=LABEL)
    c.segment((x, y + 5.0 * k), (x, y + 8.6 * k), color=bone, width=2.2, layer=LABEL)
    for j in range(5):
        v = y + (6.25 + 0.38 * j) * k
        for s in (-1, 1):
            c.path([(x, v), (x + s * 0.55 * k, v + 0.05 * k), (x + s * 0.92 * k, v - 0.22 * k)], color=bone, width=1.1, layer=LABEL)
    for s in (-1, 1):
        c.path([(x, y + 5.0 * k), (x + s * 0.75 * k, y + 5.3 * k), (x + s * 0.6 * k, y + 4.7 * k)], color=bone, width=1.8, layer=LABEL)
        c.segment((x + s * 0.58 * k, y + 4.7 * k), (x + s * 0.55 * k, y + 0.4 * k), color=bone, width=2.0, layer=LABEL)
        c.segment((x + s * 1.35 * k, y + 7.7 * k), (x + s * 1.45 * k, y + 4.3 * k), color=bone, width=1.6, layer=LABEL)
        c.segment((x, y + 8.1 * k), (x + s * 1.3 * k, y + 7.8 * k), color=bone, width=1.4, layer=LABEL)
    organs(c, 10.0, 1.05, 5.25)


@figure("p10-13-glucose-and-its-double", size=(FULL, 2.55), aspect="auto", kind="structure",
        alt="Two flat rings of six with the same groups. Left glucose with an OH group below carbon 2. Right the marked double with a fluorine atom in the same place, in violet.")
def double(c):
    """P10, Chapter 13, fig:pet-double."""
    page(c, FULL, 2.55)
    for x, second, name, sub in ((3.3, "OH", "glucose", ""), (10.0, "F", "its double", "")):
        p = flat(c, x, 3.55, 1.45, second)
        bold(c, x, 6.05, name)
        q = p[2]
        c.circle((q[0], q[1] - 0.9), 0.46, color=FLUOR if second == "F" else GREY, fill=None, width=1.0, layer=MARK)
        words(c, q[0] + 0.12, q[1] + 0.27, "2", color=GREY, size="footnotesize", pos="left")
    way(c, (6.1, 3.5), (7.3, 3.5), color=GREY)
    words(c, 11.9, 1.45, r"$^{18}$F for OH", color=FLUOR)
    words(c, 6.7, 0.35, "of the five OH groups one has been changed", color=GREY)


@figure("p10-13-goes-in-cannot-go-on", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="Two rows through the wall of a cell. Above, glucose passes the door, gets a phosphate group and goes on to the next steps. Below, the marked double passes the same door and gets the same phosphate group. The way on is crossed out, and so is the way back.")
def goes_in(c):
    """P10, Chapter 13, fig:pet-goes-in."""
    page(c, FULL, 3.2)
    c.rounded_rect(3.55, 0.95, 13.2, 7.35, 0.4, color=None, fill="#FEF7ED", layer=BACK)
    c.segment((3.55, 0.95), (3.55, 7.35), color="#B45309", width=4.0)
    words(c, 1.7, 7.7, "blood", color=GREY)
    words(c, 8.4, 7.7, "inside the cell", color=GREY)
    for y, mark, name in ((5.85, False, "glucose"), (2.75, True, "its double")):
        door(c, 3.55, y, 1.2)
        rect(c, 3.4, y - 0.42, 3.7, y + 0.42, color=None, fill="#FEF7ED", layer=MARK)
        hexagon(c, 1.3, y, 0.42, mark)
        bold(c, 1.3, y - 1.0, name, color=FLUOR if mark else GLUCOSE)
        way(c, (2.05, y), (4.75, y), color=GREY)
        hexagon(c, 5.45, y, 0.42, mark)
        way(c, (6.15, y), (7.6, y), color=GREY)
        hexagon(c, 8.4, y, 0.42, mark, phosphate=True)
        way(c, (9.2, y), (10.75, y), color=GREY)
    words(c, 6.9, 6.35, "phosphate", color="#6D28D9")
    words(c, 6.9, 3.25, "phosphate", color="#6D28D9")
    lines(c, 10.95, 6.05, ("energy and", "building blocks"), color=GOOD)
    cross(c, 9.95, 2.75, 0.3)
    lines(c, 10.95, 3.2, ("the next", "enzyme finds", "no OH here"), color=BAD)
    c.arrow((8.3, 1.95), (4.1, 1.35), color=GREY, width=1.4)
    cross(c, 6.2, 1.66, 0.26)
    words(c, 8.55, 1.5, "too much charge for the door", pos="right", color=BAD)
    says(c, "a model, only the first steps are drawn")


ROWS = (("lung", 0.40, 0.07, 0.83, 0), ("muscle, thigh", 0.55, 0.36, 1.41, 0), ("bone", 1.90, 1.12, 4.87, 0), ("kidney", 2.03, 0.67, 3.03, 0), ("liver", 2.26, 1.31, 3.11, 0),
        ("heart", 4.48, 0.72, 14.50, 0), ("brain, grey matter", 8.08, 4.85, 13.56, 0), ("inflammation, infection", 4.60, 2.54, 9.33, 1), ("cancer of the lung (glands)", 9.88, 1.38, 24.3, 2))


@figure("p10-13-who-else-shines", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Nine bars for the uptake of the marked sugar. In healthy places: lung 0.4, thigh muscle 0.55, bone 1.9, kidney 2.0, liver 2.3, heart 4.5 and grey matter of the brain 8.1. In inflamed places 4.6. In a cancer of the lung 9.9. The thin lines for the range from the lowest to the highest value overlap widely.")
def who_else(c):
    """P10, Chapter 13, fig:pet-who-else."""
    page(c, FULL, 3.3)
    p = Plot(c, (4.75, 1.45, 12.9, 7.75), (0, 25), (0, 9.4))
    p.axes((0, 1, 5, 10, 15, 20, 25), (), "uptake (1 = sugar spread evenly over the body)", left=True)
    p.upright(1, 0, 9.4, color=GREY, width=0.8)
    for k, (name, mid, low, high, sort) in enumerate(ROWS):
        y = 8.75 - k - (0.25 if sort else 0)
        ink = ("#0F6868", "#B45309", BAD)[sort]
        a, b = p.at(0, y - 0.3), p.at(mid, y + 0.3)
        rect(c, *a, *b, color=ink, fill=tint(ink, 0.55), width=0.9)
        c.segment(p.at(low, y), p.at(high, y), color=INK, width=1.0, layer=MARK)
        for v in (low, high):
            c.segment((p.at(v, y)[0], p.at(v, y)[1] - 0.1), (p.at(v, y)[0], p.at(v, y)[1] + 0.1), color=INK, width=1.0, layer=MARK)
        words(c, 4.6, a[1] / 2 + b[1] / 2, name, pos="left", color=ink)
    says(c, "measured, middle value and full range", 0.2)


@figure("p10-13-check-why-does-it-shine", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three cards with invented cases. P: the whole brain is bright, and the person feels well. Q: both calves are bright, and the person ran for the bus. R: a spot in the lung is bright, and the person has had a fever for a week.")
def why_shine(c):
    """P10, Chapter 13, fig:pet-why-does-it-shine."""
    page(c, FULL, 2.6)
    for k, (tag, rows) in enumerate((("P", ("feels well,", "the whole", "brain shines")), ("Q", ("ran for the", "bus, both", "calves shine")), ("R", ("a week with", "fever, a spot", "in the lung")))):
        x = 0.1 + 4.5 * k
        card(c, x, 0.65, x + 4.25, 6.3, color=PALE)
        c.rounded_rect(x + 0.15, 0.85, x + 1.95, 6.1, 0.1, color=INK, fill=DARK, width=0.8)
        body(c, x + 1.05, 0.98, 4.95, fill="#475569", layer=MARK)
        k_ = 0.495
        X, Y = x + 1.05, 0.98
        if tag == "Q":
            for s in (-1, 1):
                spot(c, X + s * 0.55 * k_, Y + 1.7 * k_, 0.25 * k_, 0.75 * k_, layer=LABEL)
        if tag == "R":
            spot(c, X - 0.6 * k_, Y + 6.9 * k_, 0.2 * k_, layer=LABEL)
        spot(c, X, Y + 9.35 * k_, 0.42 * k_, 0.5 * k_, k=0.0, layer=LABEL)
        c.text((x + 3.1, 5.5), r"\textbf{" + tag + "}", size="large")
        lines(c, x + 2.1, 4.5, rows)
    says(c, "invented cases", 0.2)
