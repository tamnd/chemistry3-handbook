"""F4, Chapter 3, fig:sal-label-shares. The share of iron on six lines of labels, from data/F4/iron-labels/extract/labels.csv."""

import csv

from _f4_tags import COUNT, MARK

from chb.figlib import FULL, figure

M = {"H": 1.008, "C": 12.011, "O": 15.999, "S": 32.06, "Fe": 55.845}


def share(**count):
    """The share of the one iron atom in percent."""
    return 100 * M["Fe"] / sum(M[k] * n for k, n in count.items())


# The formula, its share, and the height of the words over the graph.
SALTS = ((r"\mathrm{Fe(C_6H_{11}O_7)_2\cdot 2\,H_2O}", share(Fe=1, C=12, H=26, O=16), 2),
         (r"\mathrm{Fe(C_6H_{11}O_7)_2}", share(Fe=1, C=12, H=22, O=14), 1),
         (r"\mathrm{FeSO_4\cdot 7\,H_2O}", share(Fe=1, S=1, O=11, H=14), 0),
         (r"\mathrm{FeSO_4\cdot H_2O},\ \mathrm{FeC_4H_2O_4}", share(Fe=1, S=1, O=5, H=2), 1),
         (r"\mathrm{FeSO_4}", share(Fe=1, S=1, O=4), 0))
assert [round(s, 2) for _, s, _ in SALTS] == [11.58, 12.52, 20.09, 32.87, 36.76] and round(share(Fe=1, C=4, H=2, O=4), 2) == 32.87

with open("data/F4/iron-labels/extract/labels.csv", newline="", encoding="utf-8") as f:
    ROWS = [(r["label"], r["salt_on_the_label"], float(r["salt_mg"]), float(r["iron_mg"])) for r in csv.DictReader(f)]


@figure("f4-03-label-shares", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Six rows, A to F, each with a short bar for the share of iron that the rounded label allows. Vertical lines mark the "
            "shares of the formulas: 11.6 percent for iron gluconate dihydrate, 12.5 without water, 20.1 for iron sulfate "
            "with seven waters, 32.9 for iron sulfate with one water and also for iron fumarate, 36.8 for iron sulfate "
            "without water. B, C and F lie on 20.1, D touches 11.6, and A and E end a little left of 32.9.")
def label_shares(c):
    c.view(-5.5, 41.5, -1.6, 8.6)
    for tex, s, high in SALTS:
        c.segment((s, 0), (s, 6.45 + 0.75 * high), color=COUNT, width=0.9, dash="dashed")
        c.label((s + 0.25, 6.45 + 0.75 * high), tex, pos="right", gap=0, color=COUNT)
    c.segment((10, 0), (40, 0), color="ink", width=1.0)
    for x in range(10, 41, 5):
        c.segment((x, 0), (x, -0.13), color="ink", width=0.8)
        c.text((x, -0.5), str(x), size="footnotesize", tick=True)
    c.text((25, -1.15), r"\strut iron in the salt, percent of the mass")
    for k, (letter, words, salt, iron) in enumerate(ROWS):
        y = 5.55 - k
        low, high = 100 * (iron - 0.5) / (salt + 0.5), 100 * (iron + 0.5) / (salt - 0.5)
        c.polygon([(low, y - 0.27), (high, y - 0.27), (high, y + 0.27), (low, y + 0.27)], fill=MARK, color=MARK, width=0.6)
        c.text((9.6, y), rf"\strut \textbf{{{letter}}} {words}", pos="left", gap=0)
