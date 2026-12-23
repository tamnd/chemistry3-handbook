"""A1, Chapter 2, fig:sep-summary. The way of a sample from the bag to the clear solution, with what stays behind, what comes in, and two witnesses."""

from _a1_02 import ANALYTE, STRUT, TITRANT, W, WRONG, box, go, lines, page

from chb.figlib import FULL, figure

H = 3.0
GATES = (("dry", "a trace that flies off", "water from the air"), ("open", "a core that stays shut", "a trace in the acid"),
         ("wash", "the film in the solid", "dirt of the water"), ("fill up", "drops on the wall", "what the glass gives"))


@figure("a1-02-summary-way-of-a-sample", size=(FULL, H), aspect="auto", kind="map",
        alt="A way from left to right: the bag, then four gates, dry, open, wash and fill up, then the clear solution. Under each gate stands what can stay behind, above each what can come in. "
            "Two lines run along the whole way: the known addition below, which sees the losses, and the blank above, which sees what came in.")
def way(c):
    page(c, FULL, H)
    y, s = 4.15, 2.45
    c.path([(0.25, y - 0.55), (1.35, y - 0.55), (1.45, y + 0.5), (0.95, y + 0.75), (0.65, y + 0.75), (0.15, y + 0.5)], color="#9A7B2E", width=1.2, fill="#F2DFA6", closed=True)
    c.text((0.8, y), STRUT + "bag")
    for k, (name, out, into) in enumerate(GATES):
        x = 2.95 + s * k
        box(c, x - 0.68, y - 0.45, x + 0.68, y + 0.45, fill="#EEF3FA", color="#64748B", width=1.1)
        c.text((x, y), STRUT + f"\\textbf{{{name}}}")
        go(c, (x - s + 0.75 if k else 1.5, y), (x - 0.74, y))
        go(c, (x, y + 1.05), (x, y + 0.5), color=TITRANT, width=1.3)
        go(c, (x, y - 0.5), (x, y - 1.05), color=WRONG, width=1.3)
        a, b = into.rsplit(" ", 2)[0], " ".join(into.rsplit(" ", 2)[1:])
        lines(c, x, y + 1.5, (a, b), color=TITRANT, step=0.4)
        a, b = out.rsplit(" ", 2)[0], " ".join(out.rsplit(" ", 2)[1:])
        lines(c, x, y - 1.5, (a, b), color=WRONG, step=0.4)
    go(c, (2.95 + 3 * s + 0.75, y), (W - 1.62, y))
    x = W - 0.85
    c.polygon([(x - 0.6, y - 0.6), (x + 0.6, y - 0.6), (x + 0.66, y + 0.2), (x - 0.66, y + 0.2)], fill="#C9DDF6", color=None)
    c.path([(x - 0.7, y + 0.75), (x - 0.6, y - 0.6), (x + 0.6, y - 0.6), (x + 0.7, y + 0.75)], color="#4B5563", width=1.4)
    c.text((x, y - 0.2), STRUT + "clear")
    for v, colour, words in ((6.95, TITRANT, "the \\textbf{blank} walks along and sees what came in"),
                             (1.3, ANALYTE, "the \\textbf{known addition} walks along and sees the losses")):
        c.arrow((0.6, v), (W - 0.4, v), color=colour, width=2.0)
        c.text((W / 2, v + (0.38 if v > 5 else -0.4)), STRUT + words, color=colour)
