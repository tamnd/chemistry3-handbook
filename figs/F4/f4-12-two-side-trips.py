"""F4, Chapter 12, fig:smi-trips. A line with three brackets read in three steps, for 2,2,4-trimethylpentane."""

from _f4_12 import MARK, graph, line, molecules, page, skeleton, text, trail, write

from chb.figlib import FULL, figure

OCTANE = molecules.structure("structures/2-2-4-trimethylpentane.yaml")
LINE = write(OCTANE, [8, 6, 7, 5, 2, 1, 3, 4])
assert text(LINE) == "CC(C)CC(C)(C)C"
STOPS = ((5, 3), (13, 7), (14, 8))           # signs, atoms


@figure("f4-12-two-side-trips", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="Three pictures of a chain that grows. The line is C, C, C in brackets, C, C, C in brackets, C in brackets, C. After the first bracket "
            "three carbons are drawn. After the second and the third bracket seven carbons are drawn. After the last letter all eight are there, "
            "and the skeleton at the right shows a chain of five with three branches.")
def two_side_trips(c):
    page(c, FULL, 2.05)
    for k, (n, m) in enumerate(STOPS):
        x = 1.95 + 3.4 * k
        order = [t.atom for t in LINE if t.kind == "atom"]
        g = graph(c, OCTANE, (x, 3.2), bond=0.86, r=0.19, faded=order[m:], letter="footnotesize")
        trail(c, g, LINE, upto=m, numbers=False, off=0.14, width=1.4)
        line(c, x - 1.65, 0.75, LINE, pitch=0.222, shade=lambda t, now=LINE[:n]: "ink" if any(t is u for u in now) else "light")
        c.text((x - 1.6, 4.85), str(k + 1), color=MARK)
    skeleton(c, OCTANE, (11.95, 3.2), bond=0.6)
    c.text((12.05, 0.75), "the skeleton", color="mutedtext")
