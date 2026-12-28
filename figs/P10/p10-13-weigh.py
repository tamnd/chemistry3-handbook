"""P10, Chapter 13: two groups of an invented trial, what a middle value hides, and a dose against an answer."""

from _p10_pet import (BACK, BETA, FILL, FULL, GAMMA, GREY, INK, LABEL, MARK, MOTHER, PALE, SHINE, Plot, W, bold, card, ellipse, figure, lines, math, np, page, rect, says,
                      tint, words)

NEW = (1, 2, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16, 18, 20, 22, 24)      # months of twenty invented people with the new treatment
OLD = (1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 5, 5, 6, 6, 7, 8, 9, 11, 14, 18)            # and of twenty with the usual one
BROWN = "#B45309"


def steps(months):
    """The share of the group without a new growth, as steps."""
    x, y, n = [0], [100], len(months)
    for m in sorted(set(months)):
        x += [m, m]
        y += [y[-1], 100 * sum(v > m for v in months) / n]
    return x, y


def middle(months):
    """The first month at which half of the group or less is left."""
    x, y = steps(months)
    return next(a for a, b in zip(x, y, strict=True) if b <= 50)


@figure("p10-13-two-groups", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Two curves that go down in steps from 100 percent over 24 months. The curve of the usual treatment passes 50 percent at 4 months, the curve of the new one at 9 months. At month 24 both are at zero.")
def two_groups(c):
    """P10, Chapter 13, fig:pet-two-groups."""
    page(c, FULL, 2.9)
    p = Plot(c, (1.5, 1.45, 9.6, 6.55), (0, 24), (0, 100))
    p.axes((0, 4, 8, 12, 16, 20, 24), (0, 25, 50, 75, 100), "months after the start", "people whose tumour has not grown, percent")
    assert (middle(OLD), middle(NEW)) == (4, 9)
    p.level(50, 0, 9, color=GREY, width=0.9)
    for m, col in ((OLD, BROWN), (NEW, MOTHER)):
        x, y = steps(m)
        p.points(x, y, color=col, width=2.2)
        p.upright(middle(m), 0, 50, color=col, width=1.0)
        p.rings([middle(m)], [50], color=col)
    words(c, 9.95, 6.2, "new treatment", color=MOTHER, pos="right")
    words(c, 9.95, 5.74, "median 9 months", pos="right")
    words(c, 9.95, 4.9, "usual treatment", color=BROWN, pos="right")
    words(c, 9.95, 4.44, "median 4 months", pos="right")
    lines(c, 9.95, 3.5, ("20 people in", "each group"), color=GREY)
    says(c, "invented")


@figure("p10-13-what-the-middle-says", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Two rows of twenty rings each, one ring for each person, against the months. The upper row, the new treatment, reaches from 1 to 24 months with the middle at 9. The lower row reaches from 1 to 18 months with the middle at 4. The rows overlap widely.")
def what_middle(c):
    """P10, Chapter 13, fig:pet-what-the-middle-says."""
    page(c, FULL, 2.9)
    p = Plot(c, (2.9, 1.45, 12.9, 6.55), (0, 25), (0, 10))
    p.axes((0, 4, 8, 12, 16, 20, 24), (), "months until the tumour grew", "")
    for base, m, col, name in ((5.6, NEW, MOTHER, "new"), (0.7, OLD, BROWN, "usual")):
        words(c, 2.7, p.at(0, base + 0.2)[1], name, color=col, pos="left")
        seen = {}
        for v in m:
            seen[v] = seen.get(v, 0) + 1
            p.rings([v], [base + 1.05 * (seen[v] - 1)], color=col, r=3.0)
        t = middle(m)
        p.upright(t, base - 0.55, base + 3.4, color=INK, width=1.4)
        p.text(t + 0.3, base + 3.1, f"middle: {t} months", pos="right")
    p.level(5.0, color=PALE, width=0.8, dash="solid")
    p.text(24, 6.75, "longest: 24", color=MOTHER, pos="left")
    says(c, "invented")


@figure("p10-13-check-read-the-trial", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Four cards with sentences about the invented trial. A: Each person got five more months. B: Half of the people with the new treatment had nine months or more without growth. C: The new treatment works for everybody. D: The new treatment has no side effects.")
def read_trial(c):
    """P10, Chapter 13, fig:pet-read-the-trial."""
    page(c, FULL, 2.35)
    text = (("A", ("Every person with the new", "treatment got five months more.")), ("B", ("With the new treatment half had", "nine months or more without growth.")),
            ("C", ("The new treatment", "helps everybody.")), ("D", ("The figure shows that the new", "treatment has no side effects.")))
    for k, (tag, two) in enumerate(text):
        x, y = 0.15 + 6.65 * (k % 2), 5.6 - 2.45 * (k // 2)
        card(c, x, y - 2.1, x + 6.45, y, color=GREY)
        bold(c, x + 0.45, y - 1.05, tag)
        lines(c, x + 0.95, y - 0.82, two)
    says(c, "invented")


@figure("p10-13-dose-and-answer", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A balance with two pans. On the left pan lie the dose, the time and the worry. On the right pan lie the answer and what changes after it. Below stands: the doctor and the patient fill both pans.")
def dose_and_answer(c):
    """P10, Chapter 13, fig:pet-dose-and-answer."""
    page(c, FULL, 2.75)
    x, top = 6.73, 5.95
    c.segment((x, 1.35), (x, top), color=INK, width=3.0)
    c.polygon([(x - 1.0, 1.15), (x + 1.0, 1.15), (x + 0.5, 1.45), (x - 0.5, 1.45)], color=INK, fill=tint(GREY, 0.3), width=1.0, layer=FILL)
    c.segment((x - 3.3, top), (x + 3.3, top), color=INK, width=3.0)
    c.circle((x, top), 0.16, color=INK, fill="white", width=1.4, layer=MARK)
    for s, col, items, head in ((-1, BROWN, ("the dose", "time and worry", "a false alarm"), "what it costs"), (1, GAMMA, ("an answer that is needed", "a treatment that fits", "a treatment avoided"), "what it can bring")):
        u = x + 3.3 * s
        for v in (-2.3, 2.3):
            c.segment((u, top), (u + v, 2.55), color=GREY, width=0.9, layer=BACK)
        c.path([(u + 2.5 * math.cos(a), 2.55 + 0.5 * math.sin(a)) for a in np.linspace(math.pi, 2 * math.pi, 40)], color=INK, width=1.6)
        c.segment((u - 2.5, 2.55), (u + 2.5, 2.55), color=INK, width=1.6)
        for k, t in enumerate(items):
            rect(c, u - 2.1, 2.62 + 0.66 * k, u + 2.1, 3.22 + 0.66 * k, color=col, fill=tint(col, 0.88), width=0.9)
            words(c, u, 2.92 + 0.66 * k, t)
        bold(c, u, 6.35, head, color=col)
    says(c, "our picture")


@figure("p10-13-ladder-with-two-marks", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A scale of effective dose from 0.01 to 100 millisieverts that grows by tens. An X-ray picture of the chest lies at 0.02 to 0.1. Natural radiation in a year goes from 1 to 14 with the mean at 3. The mean person in the United States gets 6.2 in a year from all sources. A scan with many X-ray pictures, a CT, lies at 1 to 10.")
def ladder(c):
    """P10, Chapter 13, fig:pet-ladder."""
    page(c, FULL, 2.6)
    p = Plot(c, (5.0, 1.45, 12.7, 6.2), (-2, 2), (0, 4))
    for v in range(-2, 3):
        c.segment(p.at(v, 0), p.at(v, 4), color=PALE, width=0.7)
    p.axes((-2, -1, 0, 1, 2), (), "effective dose, mSv", "", fx=lambda v: f"{10.0**v:g}", left=False)
    rows = (("a chest X-ray, one picture", 0.02, 0.1, None, SHINE), ("a CT, one examination", 1, 10, None, SHINE), ("natural radiation, one year", 1, 14, 3.0, MOTHER),
            ("all sources, one year, US mean", 6.2, 6.2, 6.2, MOTHER))
    for k, (name, a, b, m, col) in enumerate(rows):
        y = 3.5 - k
        words(c, 4.8, p.at(0, y)[1], name, pos="left")
        if b > a:
            c.segment(p.at(math.log10(a), y), p.at(math.log10(b), y), color=tint(col, 0.35), width=6.0)
            p.text(math.log10(b) + 0.12, y, f"{a:g} to {b:g}", pos="right")
        if m:
            c.circle(p.at(math.log10(m), y), 0.11, color=INK, fill=INK, layer=MARK)
            if m == 3.0:
                p.text(math.log10(m), y + 0.36, "mean 3.0")
            else:
                p.text(math.log10(m) + 0.12, y, f"{m:g}", pos="right")
    says(c, "measured and computed by the agencies")
