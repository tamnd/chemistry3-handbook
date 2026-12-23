"""A1, Chapter 14, fig:qua-tests. Six tests of a method, each with a small picture and the chapter where it was learned."""

from _a1_14 import ANALYTE, GREY, RIGHT, TITRANT, WRONG, card, cross, page, thermometer, tint, words

from chb.figlib import FULL, figure


@figure("a1-14-tests-before-use", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="Six cards. Only this one: a blue circle among grey and orange ones. How little, how much: a line with two ends. Does all of it come back: a full and a nearly full glass. How far does it "
            "scatter: points around a line. When is it nothing: a small signal beside a noisy line. A little careless: a thermometer. Each card names a chapter, and the last one says: this chapter.")
def tests(c):
    page(c, FULL, 3.3)
    heads = (("Only this one?", "Chapter 2"), ("How little, how much?", "Chapter 11"), ("Does all come back?", "Chapter 2"), ("How far does it scatter?", "Volume F3"),
             ("When is it nothing?", "Chapter 11"), ("And a little careless?", "this chapter"))
    for k, (head, where) in enumerate(heads):
        x, y = 0.1 + 4.45 * (k % 3), 4.3 - 4.2 * (k // 3)
        card(c, x, y, x + 4.3, y + 3.95, colour=TITRANT if k == 5 else GREY, strong=k == 5)
        words(c, (x + 2.15, y + 3.55), r"\textbf{" + head + "}")
        words(c, (x + 2.15, y + 0.35), where, colour=TITRANT if k == 5 else "mutedtext")
        u, v = x + 2.15, y + 2.0
        if k == 0:
            for i, (a, b, ink) in enumerate(((-1.2, 0.3, "#9CA3AF"), (-0.6, -0.5, TITRANT), (0, 0.15, ANALYTE), (0.65, 0.6, "#9CA3AF"), (0.75, -0.45, TITRANT), (1.3, 0.1, "#9CA3AF"), (-0.7, 0.65, TITRANT))):
                if ink == TITRANT:
                    c.polygon([(u + a - 0.2, v + b - 0.17), (u + a + 0.2, v + b - 0.17), (u + a, v + b + 0.2)], fill=tint(ink, 0.6), color=ink, width=0.9)
                else:
                    c.circle((u + a, v + b), 0.21, n=30, fill=tint(ink, 0.3 if ink == ANALYTE else 0.6), color=ink, width=0.9)
            c.circle((u, v + 0.15), 0.38, n=40, color=ANALYTE, width=1.4)
        elif k == 1:
            c.segment((u - 1.4, v - 0.9), (u - 1.4, v + 0.95), color="ink", width=0.6)
            c.segment((u - 1.4, v - 0.9), (u + 1.5, v - 0.9), color="ink", width=0.6)
            c.path([(u - 1.4, v - 0.55), (u - 0.95, v - 0.5), (u + 0.75, v + 0.6), (u + 1.4, v + 0.68)], color=ANALYTE, width=1.6)
            for a, b in ((-0.95, -0.5), (0.75, 0.6)):
                c.segment((u + a, v - 0.9), (u + a, v + b), color=TITRANT, width=1.0, dash="dashed")
        elif k == 2:
            for a, full, t in ((-0.75, 0.9, "50"), (0.75, 0.78, "45")):
                c.path([(u + a - 0.45, v + 0.85), (u + a - 0.38, v - 0.85), (u + a + 0.38, v - 0.85), (u + a + 0.45, v + 0.85)], color="#7C97A6", width=1.1)
                c.polygon([(u + a - 0.36, v - 0.82), (u + a + 0.36, v - 0.82), (u + a + 0.36, v - 0.82 + 1.6 * full), (u + a - 0.36, v - 0.82 + 1.6 * full)], fill=tint(ANALYTE, 0.75), color=None)
                words(c, (u + a, v - 0.2), t)
            c.arrow((u - 0.2, v), (u + 0.2, v), color="ink", width=1.0)
        elif k == 3:
            c.segment((u - 1.5, v), (u + 1.5, v), color="ink", width=0.8)
            for i, b in enumerate((0.4, -0.3, 0.1, -0.6, 0.55, 0.2, -0.25, 0.7, -0.1)):
                c.circle((u - 1.35 + 0.34 * i, v + b), 0.085, n=18, fill=ANALYTE, color=None)
        elif k == 4:
            noise = (0, 0.12, -0.1, 0.05, -0.14, 0.1, 0.0, 0.13, -0.08, 0.06, 0.4, 0.75, 0.38, 0.02, 0.1, -0.12, 0.08, -0.05, 0.11, 0)
            c.path([(u - 1.5 + 3.0 * i / 19, v - 0.3 + b) for i, b in enumerate(noise)], color=ANALYTE, width=1.2)
            c.segment((u - 1.5, v + 0.1), (u + 1.5, v + 0.1), color=WRONG, width=1.0, dash="dashed")
        else:
            thermometer(c, u - 0.75, v - 0.95, h=1.9, part=0.7)
            c.circle((u + 0.65, v), 0.55, n=50, fill="white", color="ink", width=1.1)
            c.segment((u + 0.65, v), (u + 0.65, v + 0.36), color="ink", width=1.5)
            c.segment((u + 0.65, v), (u + 1.02, v - 0.18), color="ink", width=1.0)
