"""P9, Chapter 6: the pinch of salt, one more way out, what partners do."""

from _p9_qch import (
    FULL,
    GLOW,
    GREY,
    HEAT,
    INK,
    KF,
    KNR,
    KQ,
    LIGHT,
    PALE,
    PART,
    SPIN,
    WIDE,
    ball,
    bold,
    card,
    dot,
    figure,
    glass,
    heat,
    light,
    page,
    part,
    ring,
    state,
    tint,
    turn,
    words,
)
from _streams import split

COLOURS = "real"
UNIT = "$\\mathrm{s^{-1}}$"


@figure("p9-06-opening-a-pinch-of-salt", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Two glasses of the same size with the same grey dots for quinine. Violet arrows of the same width come to both from a lamp. The left glass is bright blue and sends out four blue arrows. The right one also holds small red squares, the salt. It is pale blue and sends out two blue arrows.")
def opening(c):
    """P9, Chapter 6, fig:qch-opening."""
    page(c, FULL, 2.7)
    spots = ((0.5, 0.45), (1.5, 0.4), (2.4, 0.55), (0.95, 1.2), (2.0, 1.35), (0.45, 2.1), (1.45, 2.2), (2.45, 2.1), (0.95, 2.95), (2.0, 2.95))
    salt = ((1.0, 0.55), (1.95, 0.8), (0.45, 1.3), (1.45, 1.6), (2.5, 1.45), (0.95, 2.45), (1.9, 2.4), (0.45, 2.8), (1.5, 3.0), (2.5, 2.7))
    for n, x in enumerate((2.3, 9.0)):
        glass(c, x, 1.3, 2.9, 4.2, fill=tint(GLOW, 0.5 if n == 0 else 0.83))
        for u, v in spots:
            ball(c, x + u, 1.3 + v, 0.15)
        if n:
            for u, v in salt:
                part(c, x + u, 1.3 + v, 0.09)
        for y in (2.2, 3.4):
            light(c, (x - 1.9, y), (x - 0.15, y), color=LIGHT, width=2.4)
        for y in ((1.7, 2.6, 3.5, 4.4) if n == 0 else (2.2, 3.6)):
            light(c, (x + 3.05, y), (x + 4.2, y), color=GLOW, width=2.4)
        words(c, x + 1.45, 6.1, bold("quinine" if n == 0 else "quinine and salt"))
        words(c, x + 1.45, 0.75, "10 molecules" if n == 0 else "the same 10 molecules", color=GREY)
        words(c, x + 1.45, 0.25, "bright" if n == 0 else "half as strong", color=GLOW)
    words(c, 0.35, 4.2, "lamp", pos="right", color=LIGHT)
    words(c, 7.1, 4.2, "lamp", pos="right", color=LIGHT)


@figure("p9-06-three-views-quenching", size=(FULL, 2.8), aspect="auto", kind="three-views",
        alt="Three fields. In the glass: a few grey molecules, one with a star, and many small red squares. At the meeting: a red square touches the excited molecule, and a wavy grey arrow leaves. On the map: from S1 go down a straight blue arrow for the glow, a wavy grey arrow for heat and a second wavy arrow in red, the new way.")
def views(c):
    """P9, Chapter 6, fig:qch-three-views."""
    page(c, FULL, 2.8)
    for k, s in enumerate(("in the glass", "at the meeting", "on the map")):
        x = 0.1 + 4.45 * k
        card(c, x, 0.1, x + 4.3, 7.0)
        words(c, x + 2.15, 6.6, bold(s))
    glass(c, 0.65, 1.3, 3.2, 4.8)
    for n, (x, y) in enumerate(((1.1, 1.8), (2.9, 2.2), (1.7, 3.5), (3.3, 4.4))):
        ball(c, x, y, 0.22, excited=n == 2)
    for x, y in ((1.75, 1.75), (2.35, 1.6), (3.45, 1.65), (1.05, 2.55), (1.7, 2.6), (2.3, 2.55), (3.5, 2.95), (2.9, 3.05), (1.02, 3.35), (2.05, 3.2), (2.6, 3.8), (3.3, 3.65), (1.1, 4.2), (1.8, 4.4), (2.5, 4.6), (2.1, 3.95)):
        part(c, x, y, 0.1)
    words(c, 2.25, 0.7, "many partners, few stars")
    ball(c, 6.2, 4.3, 0.75, excited=True)
    part(c, 7.35, 4.3, 0.33)
    c.arrow((8.45, 5.5), (7.75, 4.75), color=PART, width=1.4)
    words(c, 8.4, 5.85, "the partner", pos="left", color=PART)
    heat(c, (6.7, 3.4), (7.4, 1.9), turns=3)
    words(c, 7.55, 2.3, "heat", pos="right", color=HEAT)
    words(c, 6.7, 1.2, "the star goes out,")
    words(c, 6.7, 0.7, "both go on")
    x = 9.0
    state(c, x + 0.9, x + 4.0, 1.5)
    state(c, x + 0.9, x + 4.0, 5.2)
    words(c, x + 0.5, 1.5, "S$_0$")
    words(c, x + 0.5, 5.2, "S$_1$")
    light(c, (x + 1.35, 5.2), (x + 1.35, 1.55), color=GLOW)
    heat(c, (x + 2.3, 5.2), (x + 2.3, 1.55), turns=8)
    heat(c, (x + 3.4, 5.2), (x + 3.4, 1.55), turns=8, color=PART, width=1.8)
    for u, s, hue in ((1.35, "glow", GLOW), (2.3, "heat", HEAT), (3.4, "partner", PART)):
        words(c, x + u, 5.7, s, color=hue)
    words(c, x + 2.25, 0.7, "one more way down")


@figure("p9-06-one-more-stream", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="Two pictures with streams. Above, without salt: a stream of 5.18 times ten to the seventh per second parts into light with 2.83 and heat with 2.35. Of a hundred molecules 55 give light. Below, with 10 millimoles of chloride in a litre: the stream is twice as wide, light and heat are as wide as before, and a third stream of 5.20 goes to the partner. Now 27 of a hundred give light.")
def stream(c):
    """P9, Chapter 6, fig:qch-one-more-stream. One unit of 1e7 per second is 0.24 cm high."""
    page(c, FULL, 3.6)
    f, h, q = KF / 1e7, KNR / 1e7, KQ * 0.010 / 1e7
    assert abs(f + h - 5.18) < 1e-9 and abs(q - 5.2) < 1e-9
    split(c, 3.3, 7.2, 5.6, 8.4, [(f, GLOW, 8.0), (h, HEAT, 6.35)], scale=0.24)
    split(c, 3.3, 2.75, 5.6, 8.4, [(f, GLOW, 4.55), (h, HEAT, 2.95), (q, PART, 0.95)], scale=0.24)
    for y, head, lines in ((7.2, "without salt", ("19.3 ns",)), (2.75, "with salt", ("10 mmol/L", "9.6 ns"))):
        words(c, 0.1, y + 0.5, bold(head), pos="right")
        for k, s in enumerate(lines):
            words(c, 0.1, y - 0.5 * k, s, pos="right")
    for y, name, k, n, hue in ((8.0, "light", f, 100 * f / (f + h), GLOW), (6.35, "heat", h, 100 * h / (f + h), HEAT), (4.55, "light", f, 100 * f / (f + h + q), GLOW), (2.95, "heat", h, 100 * h / (f + h + q), HEAT), (0.95, "partner", q, 100 * q / (f + h + q), PART)):
        words(c, 9.15, y + 0.24, f"{bold(name)}, ${k:.2f} \\times 10^7$ {UNIT}", pos="right", color=hue)
        words(c, 9.15, y - 0.24, f"{n:.0f} of 100", pos="right")
    c.segment((0.1, 5.35), (WIDE - 0.1, 5.35), color=PALE, width=0.8)


@figure("p9-06-what-partners-do", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A table with three rows. Take the energy: the partner is excited afterwards, told in the next chapter. Move an electron: aromatic amines give one, told in Chapter 8. Turn the spin: the molecule goes to its triplet, as with oxygen and iodide. Each row has a small drawing of an excited molecule and a partner.")
def deeds(c):
    """P9, Chapter 6, fig:qch-what-partners-do."""
    page(c, FULL, 2.9)
    for x, s in ((0.2, "the partner"), (6.0, "what is there after it"), (10.5, "example")):
        words(c, x, 6.95, bold(s), pos="right")
    for k, (name, after, more) in enumerate(((("takes the", "energy"), ("the partner is", "excited"), ("dyes that lie", "close together")), (("moves an", "electron"), ("two charged", "neighbours"), ("aromatic", "amines")), (("turns the", "spin"), ("our molecule is", "a triplet"), ("oxygen,", "iodide")))):
        y = 5.5 - 2.05 * k
        c.segment((0.1, y + 1.02), (WIDE - 0.1, y + 1.02), color=PALE, width=0.8)
        ball(c, 0.65, y, 0.36, excited=True)
        part(c, 2.35, y, 0.22)
        if k == 0:
            c.arrow((1.08, y), (2.08, y), color=INK, width=1.3)
            words(c, 1.55, y + 0.35, "energy", size="footnotesize")
        elif k == 1:
            c.arrow((2.05, y), (1.08, y), color=INK, width=1.3)
            words(c, 1.55, y + 0.35, "e$^-$", size="footnotesize")
        else:
            turn(c, (1.08, y - 0.32), (1.95, y - 0.32))
            words(c, 1.5, y + 0.3, "spin", size="footnotesize", color=SPIN)
        for x, two in ((2.95, name), (6.0, after), (10.5, more)):
            for j, s in enumerate(two):
                words(c, x, y + 0.25 - 0.5 * j, s, pos="right")


@figure("p9-06-check-new-share", size=(0.9 * FULL, 2.3), aspect="auto", kind="drawing",
        alt="A stream comes from the left and parts into three. Light is two units wide, heat is one unit wide, and the partner takes three units.")
def share(c):
    """P9, Chapter 6, fig:qch-check-new-share. The widths are 2, 1 and 3."""
    page(c, 0.9 * FULL, 2.3)
    split(c, 0.4, 3.0, 4.0, 8.2, [(2, GLOW, 5.0), (1, HEAT, 3.3), (3, PART, 1.1)], scale=0.42)
    words(c, 2.2, 3.0, bold("all that leaves"))
    for y, s, hue in ((5.0, "light, 2 units", GLOW), (3.3, "heat, 1 unit", HEAT), (1.1, "partner, 3 units", PART)):
        words(c, 9.1, y, s, pos="right", color=hue)
