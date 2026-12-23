"""A1, Chapter 1, fig:qst-seven. The seven verbs, what happens to the maize at each, and what is left in the hand."""

import numpy as np
from _a1 import page, strip
from _a1_01 import ANALYTE, EDGE, GRAIN, STRUT, W, sack

from chb.figlib import FULL, figure

DOES = {"ask": ("What will be", "decided?"), "sample": ("a probe,", "many places"), "prepare": ("a mill,", "a balance"), "separate": ("a solvent,", "a column"),
        "measure": ("a detector",), "compare": ("a known", "solution"), "tell": ("a page",)}
LEFT = {"ask": ("20 $\\mu$g/kg",), "sample": ("5 kg",), "prepare": ("50 g",), "separate": ("a few", "drops"), "measure": ("a line on", "a screen"),
        "compare": ("a number",), "tell": ("a number", "with its $\\pm$")}


def peak(c, x, y, h, colour, w=0.45):
    c.path([(x + a, y + h * np.exp(-(a / 0.09) ** 2)) for a in np.linspace(-w, w, 50)], color=colour, width=1.2)


@figure("a1-01-strip-of-seven", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="The strip of seven verbs. Ask: what will be decided; a limit of 20 micrograms in a kilogram is left. Sample: a probe at many places; 5 kilograms. "
            "Prepare: a mill and a balance; 50 grams. Separate: a solvent and a column; a few drops. Measure: a detector; a line on a screen. Compare: a "
            "known solution; a number. Tell: a page; a number with its plus or minus.")
def seven(c):
    page(c, FULL, 2.45)
    at = strip(c, 0.1, W - 0.35, 5.55, lit=("ask", "sample"), h=0.8)
    y = 2.35
    for verb, x in at.items():
        for i, t in enumerate(DOES[verb]):
            c.text((x, 4.7 - 0.45 * i), STRUT + t, color="mutedtext")
        for i, t in enumerate(LEFT[verb]):
            c.text((x, 1.35 - 0.45 * i), STRUT + t)
    c.segment((0.1, 1.72), (W - 0.1, 1.72), color="light", width=0.6)
    x = at["ask"]
    c.circle((x, y + 0.65), 0.45, n=40, fill="#FFFFFF", color=ANALYTE, width=1.1)
    c.path([(x - 0.3, y + 0.3), (x - 0.5, y - 0.05), (x - 0.08, y + 0.2)], color=ANALYTE, width=1.1)
    c.text((x, y + 0.65), STRUT + "?", color=ANALYTE)
    sack(c, at["sample"], y, 0.95, 1.1)
    x = at["prepare"]
    c.polygon([(x + a, y + 0.55 * np.exp(-(a / 0.3) ** 2)) for a in np.linspace(-0.62, 0.62, 50)], fill="#EBD48E", color=EDGE, width=0.8)
    x = at["separate"]
    c.polygon([(x - 0.17, y + 0.3), (x + 0.17, y + 0.3), (x + 0.17, y + 0.85), (x - 0.17, y + 0.85)], fill=GRAIN, color=None)
    c.path([(x - 0.17, y + 1.15), (x - 0.17, y + 0.3), (x - 0.04, y + 0.2), (x - 0.04, y + 0.12)], color="ink", width=1.0)
    c.path([(x + 0.17, y + 1.15), (x + 0.17, y + 0.3), (x + 0.04, y + 0.2), (x + 0.04, y + 0.12)], color="ink", width=1.0)
    c.circle((x, y), 0.07, n=16, fill=ANALYTE, color=None)
    for name, hs in (("measure", (0.8,)), ("compare", (0.8, 0.55))):
        x = at[name]
        c.rounded_rect(x - 0.65, y - 0.02, x + 0.65, y + 1.12, 0.08, fill="#F8FAFC", color="muted", width=0.8)
        for k, h in enumerate(hs):
            mid = x + (0 if len(hs) == 1 else -0.28 + 0.56 * k)
            peak(c, mid, y + 0.15, h, ANALYTE if k == 0 else "#B45309", 0.5 if len(hs) == 1 else 0.27)
    x = at["tell"]
    c.polygon([(x - 0.42, y), (x + 0.42, y), (x + 0.42, y + 1.15), (x - 0.42, y + 1.15)], fill="#FFFFFF", color="muted", width=0.9)
    for k in range(4):
        c.segment((x - 0.3, y + 0.95 - 0.2 * k), (x + (0.3 if k % 2 == 0 else 0.12), y + 0.95 - 0.2 * k), color="light", width=1.0)
    c.segment((x - 0.3, y + 0.15), (x + 0.3, y + 0.15), color=ANALYTE, width=1.6)
