"""A1, Chapter 12, fig:elc-inside. A cut through a combined stick for pH."""

from _a1_12 import GREY, RIGHT, SEA, STRUT, W, note, page, tint, wire

from chb.figlib import FULL, figure

X = 6.73


@figure("a1-12-inside-the-probe", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="A cut through a glass stick. In the middle a tube with acid and a silver wire with its coat ends in a ball of thin glass. Round it a wider tube holds potassium chloride and a second "
            "wire with a coat, and has a small plug at its side near the bottom. Two leads go up.")
def inside(c):
    page(c, FULL, 3.1)
    o, i, low, top = 1.35, 0.55, 1.95, 6.6
    acid, salt = tint(RIGHT, 0.75), tint(SEA, 0.72)
    c.polygon([(0.2, 0.15), (W - 0.2, 0.15), (W - 0.2, 2.95), (0.2, 2.95)], fill="#F1F5F9", color=None, layer=0)
    c.segment((0.2, 2.95), (W - 0.2, 2.95), color=GREY, width=0.7)
    c.polygon([(X - o, low), (X + o, low), (X + o, 5.9), (X - o, 5.9)], fill=salt, color=None)
    c.polygon([(X - o, 5.9), (X + o, 5.9), (X + o, top), (X - o, top)], fill="white", color=None)
    c.circle((X, 1.25), 0.85, n=60, fill=acid, color="ink", width=3.0)
    c.polygon([(X - i, 1.7), (X + i, 1.7), (X + i, 5.4), (X - i, 5.4)], fill=acid, color=None)
    c.polygon([(X - i, 5.4), (X + i, 5.4), (X + i, top), (X - i, top)], fill="white", color=None)
    for s in (-1, 1):
        c.path([(X + s * i, top), (X + s * i, 1.9)], color="ink", width=1.6)
        c.path([(X + s * o, top), (X + s * o, low), (X + s * i, low)], color="ink", width=1.6)
    c.polygon([(X + o - 0.12, 2.3), (X + o + 0.12, 2.3), (X + o + 0.12, 2.6), (X + o - 0.12, 2.6)], fill="#E7D9BE", color="ink", width=0.8)
    wire(c, X, 7.0, 1.6, 2.6)
    wire(c, X - 0.95, 7.0, 3.6, 4.6)
    c.rounded_rect(X - o - 0.1, top - 0.05, X + o + 0.1, top + 0.35, 0.08, color="ink", width=1.0, fill="#4B5563")
    c.path([(X, 7.0), (X, 7.6)], color="ink", width=1.2)
    c.path([(X - 0.95, 7.0), (X - 0.95, 7.35), (X - 0.95, 7.6)], color="ink", width=1.2)
    c.text((X + 3.55, 7.35), STRUT + "the half that answers", color=RIGHT)
    c.text((X - 3.55, 7.35), STRUT + "the half that stays", color=SEA)
    L, R = X - 2.0, X + 2.0
    note(c, L, 5.6, "potassium chloride, 3.5 mol/L", (X - 1.15, 5.4), "left")
    note(c, L, 4.35, "a silver wire with its coat", (X - 1.04, 4.2), "left")
    note(c, R, 5.0, "an acid with chloride", (X + 0.35, 4.6))
    note(c, R, 3.8, "a second wire with its coat", (X + 0.08, 2.45))
    note(c, R, 2.45, "the plug", (X + o + 0.12, 2.45))
    note(c, R, 1.25, "the ball of thin glass", (X + 0.87, 1.25))
    c.text((L, 1.25), STRUT + "the sample", pos="left", gap=0, color="mutedtext")
