"""F6, Chapter 13, fig:nmt-summary. The way of the chapter: a lump, a test, a chain, a thread, a name."""

from _f6_13 import CREAM, FULL, GREY, INK, MARK, PIECE, SLIP, WATER, bold, box, chain, dot, figure, math, page, rect, say, smooth, tint, wander

STEPS = (("a lump", ["What is inside?"]), ("a test", ["Which picture", "falls?"]), ("a chain", ["Can one", "build it?"]), ("a thread", ["Who pulled it?"]), ("a name", ["Whose is", "missing?"]))


@figure("f6-13-summary-new-matter", size=(FULL, 2.15), aspect="auto", kind="story",
        alt="Five pictures from left to right with arrows between them: a brown lump, a pipe with a low column of liquid, a tangled chain, straight chains side by side in a thread, a card with an empty line for a name. Under each stands a "
            "question that leads to the next one.")
def way(c):
    page(c, FULL, 2.15)
    for k, (name, ask) in enumerate(STEPS):
        x = 1.3 + 2.715 * k
        box(c, x - 1.15, 1.75, x + 1.15, 4.35, GREY, "white", 0.9)
        say(c, x, 4.8, bold(name), size="small")
        say(c, x, 1.3 if len(ask) > 1 else 1.1, ask, color=SLIP)
        if k < 4:
            c.arrow((x + 1.18, 3.05), (x + 1.55, 3.05), color=GREY, width=1.8)
    x = 1.3
    c.polygon([(x + (0.78 + 0.07 * math.sin(3 * a) + 0.05 * math.cos(5 * a)) * math.cos(a), 3.0 + (0.62 + 0.06 * math.sin(2 * a + 1)) * math.sin(a)) for a in (2 * math.pi * i / 60 for i in range(60))], color=PIECE, fill=tint(PIECE, 0.45), width=1.4)
    x += 2.715
    rect(c, x - 0.85, 2.0, x + 0.85, 2.9, None, WATER, 0)
    c.path([(x - 0.85, 3.0), (x - 0.85, 2.0), (x + 0.85, 2.0), (x + 0.85, 2.9), (x + 0.55, 2.9), (x + 0.55, 4.1)], color=GREY, width=1.3)
    c.path([(x + 0.31, 4.1), (x + 0.31, 2.9), (x, 2.9), (x, 3.0)], color=GREY, width=1.3)
    rect(c, x + 0.33, 2.9, x + 0.53, 3.3, None, "#A9CFE6", 0)
    c.segment((x, 2.02), (x, 2.9), color=INK, width=2.0, dash="dashed")
    x += 2.715
    chain(c, smooth(wander(33, (x - 0.95, 1.95, x + 0.95, 4.15), 34, 0.24)), PIECE, 2.0, 0)
    x += 2.715
    for i in range(6):
        chain(c, [(x - 0.95 + 1.9 * t / 24, 2.55 + 0.2 * i + 0.025 * math.sin(1.1 * t)) for t in range(25)], MARK if i == 3 else PIECE, 1.6, 0)
    x += 2.715
    box(c, x - 0.9, 2.35, x + 0.9, 3.75, INK, CREAM, 1.0)
    dot(c, x - 0.6, 3.35, "source")
    c.segment((x - 0.35, 3.3), (x + 0.65, 3.3), color=GREY, width=1.0)
    c.segment((x - 0.65, 2.75), (x + 0.65, 2.75), color=GREY, width=1.0, dash="dashed")
