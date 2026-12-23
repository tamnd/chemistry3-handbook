"""A1, Chapter 11, fig:cal-bar-numbers. The three terms under the root and what each one asks for."""

from _a1_11 import ANALYTE, INDICATOR, STRUT, TITRANT, page, tint

from chb.figlib import FULL, figure

TERMS = ((r"$\frac{1}{M}$", 1.0, "1.000", "the reading of the sample", "read it again", ANALYTE), (r"$\frac{1}{N}$", 1 / 6, "0.167", "the height of the line", "make more glasses", TITRANT),
         (r"$\frac{(c - \bar{c})^2}{S_{cc}}$", 0.16 / 70, "0.002", "the tilt of the line", "stay near the middle", INDICATOR))
assert [f"{v:.3f}" for _, v, *_ in TERMS] == [t[2] for t in TERMS] and round(sum(t[1] for t in TERMS), 3) == 1.169


@figure("a1-11-numbers-of-the-bar", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Three rows. One over M is 1.000, a long blue bar: the reading of the sample; read it again. One over N is 0.167, a short brown bar: the height of the line; make more glasses. The last term is 0.002, a bar "
            "that is hardly to be seen: the tilt of the line; stay near the middle.")
def terms(c):
    page(c, FULL, 2.3)
    for x, words in ((0.2, "term"), (2.55, "size here"), (8.35, "what it is"), (8.35, None)):
        if words:
            c.text((x, 5.45), STRUT + words, pos="right", color="mutedtext")
    c.segment((0.1, 5.1), (13.36, 5.1), color="light", width=1.0)
    for k, (sign, v, number, what, do, ink) in enumerate(TERMS):
        y = 4.2 - 1.6 * k
        c.text((0.2, y), sign, pos="right")
        w = 4.1 * v
        c.polygon([(2.6, y - 0.3), (2.6 + max(w, 0.03), y - 0.3), (2.6 + max(w, 0.03), y + 0.3), (2.6, y + 0.3)], fill=tint(ink, 0.35), color=ink, width=1.0)
        c.text((2.75 + w, y), STRUT + number, pos="right", color=ink)
        c.text((8.35, y + 0.27), STRUT + what, pos="right")
        c.text((8.35, y - 0.27), STRUT + r"\textit{" + do + "}", pos="right", color=ink)
