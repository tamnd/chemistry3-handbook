"""P4, Chapter 11, fig:hel-error-more-is-always-faster. What twice as much does, for an enzyme and for a guest with a partner."""

from _p4_11 import BACK, FORWARD, FULL, frame, full, page

from chb.figlib import figure

enzyme = lambda s: full(2 * s) / full(s)
partner = lambda a: 2 * ((1 + a) / (1 + 2 * a)) ** 2      # little B, ex:hel-two-on-one
assert round(enzyme(4), 1) == 1.1 and round(full(4), 2) == 0.8 and round(full(8), 2) == 0.89 and partner(1e4) < 0.501


@figure("p4-11-error-more-is-always-faster", size=(FULL, 2.6), kind="graph",
        alt="Two graphs of the factor in the rate when the amount is doubled. Left, crossed out: a flat line at 2. Right: for an enzyme the factor "
            "falls from 2 to 1, and for a guest on a surface with a partner it falls from 2 to one half.")
def two(c):
    page(c, FULL, 2.6)
    for x, words in ((1.0, "the wrong idea"), (6.8, "what you get")):
        w = 3.6
        f = frame(c, (-2, 2), (0, 2.5), (x, 1.05, x + w, 5.0))
        f.axes("\\text{start}", "\\text{factor}", "", "", xticks=(-2, 0, 2), yticks=(0, 0.5, 1, 1.5, 2), over=0.25,
               xticklabels=["0.01", "1", "100"])
        c.text((x + w / 2, 6.2), words, pos="center")
        if x < 2:
            f.curve(lambda _: 2.0, -2, 2, color="ink")
            for a, b in (((3.9, 2.3), (4.5, 2.9)), ((3.9, 2.9), (4.5, 2.3))):
                c.segment(a, b, color=BACK, width=2.6)
        else:
            f.curve(lambda s: enzyme(10 ** s), -2, 2, color=FORWARD)
            f.curve(lambda s: partner(10 ** s), -2, 2, color=BACK)
            c.text(f(2, 1.01), "an enzyme", pos="right", gap=5, color=FORWARD)
            c.text(f(2, 0.67), "a guest with", pos="right", gap=5, color=BACK)
            c.text(f(2, 0.38), "a partner", pos="right", gap=5, color=BACK)
