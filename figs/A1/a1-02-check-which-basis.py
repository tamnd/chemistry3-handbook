"""A1, Chapter 2, fig:sep-check-basis. Three labels: one on the dry mass, one as sold, one that does not say it."""

from _a1_02 import STRUT, W, page

from chb.figlib import FULL, figure

H = 1.5
LABELS = (("Dried mint leaves", "iron 88 mg/kg", "on the dry mass"), ("Cheese", "calcium 0.70 g in 100 g", "of the cheese as sold"),
          ("Soil from field 17", "phosphorus 620 mg/kg", "method: melt"))


@figure("a1-02-check-which-basis", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three labels with a hole for a string. " + " ".join(f"({'abc'[i]}) {', '.join(t)}." for i, t in enumerate(LABELS)))
def labels(c):
    page(c, FULL, H)
    w = (W - 0.8) / 3
    for i, t in enumerate(LABELS):
        x = 0.1 + i * (w + 0.3)
        c.polygon([(x, 0.7), (x, 3.0), (x + 0.45, 3.45), (x + w - 0.05, 3.45), (x + w - 0.05, 0.25), (x + 0.45, 0.25)], fill="#FFFBEB", color="#92702A", width=1.1)
        c.circle((x + 0.38, 1.85), 0.12, n=24, fill="white", color="#92702A", width=1.0)
        c.text((x + 0.62, 3.02), STRUT + f"({'abc'[i]}) \\textbf{{{t[0]}}}", pos="right")
        c.text((x + 0.62, 1.95), STRUT + t[1], pos="right")
        c.text((x + 0.62, 1.0), STRUT + t[2], pos="right")
