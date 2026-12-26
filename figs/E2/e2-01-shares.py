"""E2, Chapter 1, Section 3: why most losses are shares, and where the loss meets the source."""

from _e2_01 import (
    FULL,
    GREY,
    INK,
    STUFF,
    Plot,
    figure,
    flow,
    np,
    page,
    tint,
    tub,
    words,
)

SINK = "#7C2D12"                          # the line of the loss


@figure("e2-01-the-same-door", size=(FULL, 2.4), kind="particles",
        alt="Two boxes of the same size with a door in the right wall. In the left box are 100 dots, and 10 of them, drawn red, are on their way out. In the right box are 50 dots, and 5 of them are red.")
def door(c):
    page(c, FULL, 2.4)
    rng = np.random.default_rng(3)
    for x, n in ((0.6, 100), (7.4, 50)):
        w, h, y = 4.3, 3.9, 1.2
        c.path([(x + w, y + 1.5), (x + w, y), (x, y), (x, y + h), (x + w, y + h), (x + w, y + 2.4)], color=INK, width=2.0)
        cells = [(i, j) for i in range(12) for j in range(11)]
        near = sorted(cells, key=lambda q: (q[0] - 12) ** 2 + (q[1] - 5) ** 2)[:14]
        out = [near[k] for k in rng.permutation(14)[: n // 10]]
        rest = [q for q in cells if q not in out]
        stay = [rest[k] for k in rng.permutation(len(rest))[: n - n // 10]]
        for group, ink in ((stay, "#64748B"), (out, STUFF)):
            for i, j in group:
                u, v = x + 0.22 + (w - 0.44) * i / 11 + rng.uniform(-0.05, 0.05), y + 0.22 + (h - 0.44) * j / 10 + rng.uniform(-0.05, 0.05)
                c.circle((u, v), 0.09, color=ink, fill=tint(ink, 0.35) if ink == STUFF else tint(ink, 0.6), width=0.8)
        flow(c, (x + w + 0.08, y + 1.95), (x + w + 1.35, y + 1.95), 0.3 * n / 100, source=False)
        words(c, x + w + 0.7, y + 2.65, rf"\textbf{{{n // 10}}}", STUFF)
        words(c, x + w / 2, 0.6, f"{n} inside, {n // 10} leave: a tenth")


@figure("e2-01-loss-is-a-share", size=(FULL, 2.6), kind="graph",
        alt="A graph of the flow in a year against the store from 0 to 1000. The loss is a straight line through zero that reaches 100 at 1000. The source is a level line at 50. They cross at a store of 500. Left of the crossing the store grows, right of it the store falls.")
def share(c):
    page(c, FULL, 2.6)
    p = Plot(c, (1.6, 1.15, 12.4, 5.85), (0, 1000), (0, 100))
    p.axes((0, 250, 500, 750, 1000), (0, 25, 50, 75, 100), "store in units", "flow in units a year")
    p.curve(lambda m: 0.1 * m, color=SINK, width=1.8, n=2)
    p.level(50, color=STUFF, width=1.8, dash="solid")
    p.upright(500, 0, 50, color=GREY)
    p.dots([500], [50], r=3.0)
    p.text(905, 78, "the loss", SINK, pos="right")
    p.text(850, 44, "the source", STUFF)
    p.text(520, 33, "here both are equal", pos="right")
    for a, b, y, said in ((130, 380, 66, "store grows"), (870, 620, 8, "store falls")):
        c.arrow(p.at(a, y), p.at(b, y), color=INK, width=1.6)
        p.text((a + b) / 2, y + 8, said)


@figure("e2-01-too-full-too-empty", size=(FULL, 2.4), kind="drawing",
        alt="Three tubs with the same wide arrow in. The first is a quarter full, its arrow out is thin and an arrow beside the level points up. The second is half full, and both arrows have one width. The third is nearly full, its arrow out is wider than the one in, and an arrow beside the level points down.")
def full(c):
    page(c, FULL, 2.4)
    for k, (level, name) in enumerate(((0.24, "too empty"), (0.48, "just right"), (0.86, "too full"))):
        x = 0.9 + 4.4 * k
        flow(c, (x + 1.3, 5.7), (x + 1.3, 4.5), 0.42)
        top = tub(c, x, 2.05, x + 2.6, 4.2, level, hole=0.95, water="#E8A3B1", mark=False)
        c.segment((x, top), (x + 2.6, top), color=STUFF, width=1.3)
        flow(c, (x + 1.3, 1.97), (x + 1.3, 0.95), 0.42 * level / 0.48, source=False)
        words(c, x + 1.3, 0.42, name)
        if k != 1:
            s = 1 if k == 0 else -1
            c.arrow((x + 2.95, top - 0.35 * s), (x + 2.95, top + 0.55 * s), color=INK, width=1.6)
        else:
            c.segment((x + 2.75, top), (x + 3.15, top), color=INK, width=1.6)


@figure("e2-01-check-crossing", size=(FULL, 2.4), kind="graph",
        alt="A graph of the flow in a year from 0 to 40 against the store from 0 to 200, with a grid. The loss is a line through zero and through the point 200, 40. Source 1 is a level line at 20 and source 2 a level line at 30.")
def crossing(c):
    page(c, FULL, 2.4)
    p = Plot(c, (1.6, 1.15, 11.6, 5.35), (0, 200), (0, 40))
    for m in range(0, 201, 25):
        c.segment(p.at(m, 0), p.at(m, 40), color="light", width=0.6, layer=0)
    for f in range(0, 41, 5):
        c.segment(p.at(0, f), p.at(200, f), color="light", width=0.6, layer=0)
    p.axes((0, 50, 100, 150, 200), (0, 10, 20, 30, 40), "store in units", "flow in units a year")
    p.curve(lambda m: 0.2 * m, color=SINK, width=1.8, n=2)
    p.level(20, color=STUFF, width=1.6, dash="solid")
    p.level(30, color=STUFF, width=1.6, dash="dashed")
    for f, name, ink in ((20, "source 1", STUFF), (30, "source 2", STUFF), (39.2, "loss", SINK)):
        c.text((11.75, p.at(0, f)[1]), r"\strut " + name, color=ink, pos="right", gap=0)
