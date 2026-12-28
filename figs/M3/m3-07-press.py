"""M3, Chapter 7, Section 3: a triangle under a push, the stretch by a voltage, two layers that bend, and four things to sort."""

from _m3_07 import *

WHITE = "#F6EFE6"


@figure("m3-07-press-a-triangle", size=(FULL, 2.5), aspect="auto", kind="particles",
        alt="A plus charge with three minus charges around it. At rest the plus sits in the middle of the three. Under a push from above the lower two minus charges spread, the middle of the three minus charges "
            "lies above the plus, and a moment points down.")
def press(c):
    page(c, FULL, 2.5)
    c.segment((6.3, 0.4), (6.3, 6.0), color="muted", width=0.6)
    r = 1.55
    for x, deg, on in ((3.1, 60, 0), (9.0, 82, 1)):
        low = -r * math.cos(math.radians(deg))
        y = 3.0 if on else 3.05
        ends = [(x, y + r), (x - r * math.sin(math.radians(deg)), y + low), (x + r * math.sin(math.radians(deg)), y + low)]
        for p in ends:
            c.segment((x, y), p, color=GREY, width=1.6)
        c.path(ends, closed=True, color=MINUS, width=0.8, dash="dashed", layer=BACK)
        for p in ends:
            charge(c, *p, -1, 0.3)
        charge(c, x, y, 1, 0.24 if on else 0.3)
        m = sum(p[1] for p in ends) / 3
        if on:
            c.circle((x, m), 0.1, fill="#ffffff", color=MINUS, width=1.5, layer=LABEL)
            c.path([(x + 0.13, m + 0.04), (x + 1.25, m + 0.55)], color=LINE, width=0.7)
            words(c, x + 1.3, m + 0.72, ["middle of the", "three minus"], pos="right", gap=0)
            arrow(c, x, y + r + 1.25, x, y + r + 0.42, CRACK, 3.0)
            words(c, x + 0.3, y + r + 0.95, "push", pos="right", gap=0)
            arrow(c, x, y - 1.65, x, y - 0.75, CRACK, 3.0)
            arrow(c, 12.45, y + 0.15, 12.45, y - 1.0, PLUS, 2.4)
            words(c, 12.45, y - 1.3, "moment")
    words(c, 3.1, 1.2, "at rest: no moment")
    words(c, 3.1, 0.7, "the plus sits in the middle")
    says(c, 13.35, 0.28, "drawn, the shifts are far too large")


@figure("m3-07-voltage-makes-longer", size=(FULL, 2.65), aspect="auto", kind="graph",
        alt="Stretch against voltage, both in powers of ten. Two parallel lines. PZT with 466 picometres for each volt gives 0.47 nanometres at 1 volt and 0.47 micrometres at 1000 volts. "
            "Quartz with 2.31 picometres for each volt lies two hundred times lower.")
def longer(c):
    page(c, FULL, 2.65)
    at = powers(c, (2.0, 1.35, 12.4, 5.75), (1, 1e4), (1e-3, 1e4), [(0, "1 V"), (1, "10 V"), (2, "100 V"), (3, "1000 V"), (4, "10,000 V")],
                [(-3, "1 pm"), (-2, "10 pm"), (-1, "0.1 nm"), (0, "1 nm"), (1, "10 nm"), (2, "0.1 µm"), (3, "1 µm")], "voltage on the block", "stretch", minor=False)
    for d, col, w, u, dy in ((466, SOLID, "PZT, 466 pm for each volt", 12, 0.95), (2.31, PULL, "quartz, 2.31 pm for each volt", 65, -0.55)):
        c.path([at(1, d * 1e-3), at(1e4, d * 10)], color=col, width=2.0)
        p = at(u, d * u * 1e-3)
    p = at(1000, 466)
    mark(c, *p, SOLID)
    words(c, p[0] + 0.15, p[1] - 0.3, "0.47 µm", pos="right", gap=0)
    q = at(1000, 2.31)
    mark(c, *q, PULL)
    words(c, q[0] + 0.15, q[1] - 0.3, "2.3 nm", pos="right", gap=0)
    words(c, 2.4, 5.35, "PZT, 466 pm for each volt", pos="right", gap=0, colour=SOLID)
    words(c, 6.0, 1.72, "quartz, 2.31 pm for each volt", pos="right", gap=0, colour=PULL)
    says(c, 13.35, 0.28, "computed from measured numbers")


def strip(c, x, y, long_, k, thick=0.24):
    """Two layers with the curvature k (1/cm, plus: the middle stands up), ceramic above metal, with the middle of the lower face at (x, y)."""
    n = 40

    def at(u, v):
        if abs(k) < 1e-6:
            return x + u, y + v
        big = 1 / k
        a = u * k
        return x + (big + v) * math.sin(a), y - big + (big + v) * math.cos(a)

    for v0, v1, col, line_ in ((0, thick, tint(METAL, 0.4), LINE), (thick, 2 * thick, WHITE, SOLID)):
        us = [-long_ / 2 + long_ * i / n for i in range(n + 1)]
        c.path([*[at(u, v0) for u in us], *[at(u, v1) for u in us[::-1]]], closed=True, color=line_, width=1.0, fill=col, layer=FILL)


@figure("m3-07-a-speaker-that-bends", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="A layer of ceramic on a layer of metal, three times. Without a voltage the pair is flat. With a voltage one way the ceramic is longer and the pair bends up in the middle. "
            "With the voltage turned round the ceramic is shorter and the pair bends down in the middle.")
def bends(c):
    page(c, FULL, 2.05)
    for i, (k, a, b) in enumerate(((0, "no voltage", "both as long as before"), (0.2, "voltage one way", "the ceramic gets longer"), (-0.2, "voltage turned round", "the ceramic gets shorter"))):
        x = 2.3 + 4.4 * i
        panel(c, x - 2.1, 0.25, x + 2.1, 4.95)
        words(c, x, 4.6, a)
        strip(c, x, 2.25 + (0.12 if k > 0 else -0.12 if k < 0 else 0), 3.3, k)
        if k:
            arrow(c, x, 3.2 if k > 0 else 1.75, x, 3.95 if k > 0 else 1.05, CRACK, 2.4) if k > 0 else arrow(c, x, 1.85, x, 1.15, CRACK, 2.4)
        else:
            c.segment((x + 0.9, 2.62), (x + 1.2, 3.35), color=SOLID, width=0.8)
            words(c, x + 1.0, 3.6, "ceramic")
            c.segment((x - 0.9, 2.35), (x - 1.1, 1.55), color=LINE, width=0.8)
            words(c, x - 0.9, 1.32, "metal")
        words(c, x, 0.65, b)


@figure("m3-07-check-forwards-backwards", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Four things: a lighter for a stove, the beeper of a watch, the needle of a microscope above a row of atoms, and a pickup under the string of a guitar.")
def sort(c):
    page(c, FULL, 1.95)
    names = (["lighter for a", "stove"], ["beeper of a", "watch"], ["needle of a", "microscope"], ["pickup of a", "guitar"])
    for i, w in enumerate(names):
        x = 1.75 + 3.3 * i
        panel(c, x - 1.55, 0.25, x + 1.55, 4.7)
        words(c, x, 0.85, w)
        if i == 0:
            poly(c, box(0.5, 1.5), x + 0.55, 1.95, 35, LINE, tint(CRACK, 0.5), 1.0)
            poly(c, box(0.16, 1.5), x - 0.31, 3.18, 35, LINE, tint(METAL, 0.5), 1.0)
            c.path([(x - 0.8, 3.86), (x - 0.98, 4.02), (x - 0.82, 4.08), (x - 1.0, 4.3)], color="#D97706", width=1.6)
        if i == 1:
            slab(c, x - 0.8, 2.0, x + 0.8, 2.15, METAL, 0.4)
            rect(c, x - 0.5, 2.15, x + 0.5, 2.3, colour=SOLID, width=1.0, fill=WHITE, layer=FILL)
            for r in (0.55, 0.95, 1.35):
                c.path([(x + r * math.cos(math.radians(a)), 2.35 + r * math.sin(math.radians(a))) for a in range(45, 136, 6)], color=PULL, width=1.3)
        if i == 2:
            rect(c, x - 0.35, 3.3, x + 0.35, 4.3, colour=SOLID, width=1.0, fill=WHITE, layer=FILL)
            c.path([(x - 0.22, 3.3), (x + 0.22, 3.3), (x, 2.45)], closed=True, color=LINE, width=1.0, fill=tint(METAL, 0.4), layer=FILL)
            for k in range(7):
                c.circle((x - 1.2 + 0.4 * k, 1.95), 0.2, fill=tint(METAL, 0.75), color=LINE, width=0.8, layer=FILL)
        if i == 3:
            slab(c, x - 1.3, 1.6, x + 1.3, 2.0, "#92400E", 0.6)
            rect(c, x - 0.3, 2.0, x + 0.3, 2.35, colour=SOLID, width=1.0, fill=WHITE, layer=FILL)
            c.segment((x - 0.12, 2.35), (x, 2.62), color=LINE, width=1.4)
            c.segment((x + 0.12, 2.35), (x, 2.62), color=LINE, width=1.4)
            for sg in (0.0, 0.32, -0.32):
                c.path([(x + 1.35 * (k / 12 - 1) + 0, 2.95 - 0.33 + 0.33 + sg * math.sin(math.pi * k / 12) - 0.33 * k / 12) for k in range(13)], color=LINE if sg == 0 else "muted", width=1.4 if sg == 0 else 0.8)
            c.segment((x, 2.62), (x + 1.35, 2.95), color=LINE, width=1.4)
