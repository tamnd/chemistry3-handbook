"""A1, Chapter 9, fig:grv-label-against-dish. Three numbers for one water: a sum, and residues at two temperatures."""

from _a1_09 import ANALYTE, STRUT, W, crucible, head, lines, page

from chb.figlib import FULL, figure

H = 2.5


@figure("a1-09-label-against-dish", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three panels. First: a list of ions with a sum line, never dried. Second: a dish in an oven with the thermometer at 180 degrees. Third: a dish in an oven with the thermometer at 103 to 105 degrees.")
def three(c):
    page(c, FULL, H)
    s = W / 3
    head(c, [(i + 0.5) * s for i in range(3)], 5.95, ("sum of the ions", "residue at 180 °C", "residue at 103 to 105 °C"))
    for i in (1, 2):
        c.segment((i * s, 0.2), (i * s, 6.2), color="light", width=0.8)
        x, y = (i + 0.5) * s, 1.75
        c.rounded_rect(x - 1.75, y, x + 1.75, y + 3.6, 0.15, fill="#E5E7EB", color="#4B5563", width=1.4)
        c.rounded_rect(x - 1.5, y + 0.3, x + 0.75, y + 3.3, 0.08, fill="#FFF7ED", color="#4B5563", width=0.9)
        c.segment((x - 1.5, y + 1.0), (x + 0.75, y + 1.0), color="#4B5563", width=1.1)
        crucible(c, x - 0.38, y + 1.03, 1.1, 0.6, 0.35)
        tx, part = x + 1.25, 0.86 if i == 1 else 0.5
        c.rounded_rect(tx - 0.11, y + 0.75, tx + 0.11, y + 3.2, 0.1, fill="white", color="#4B5563", width=0.9)
        c.circle((tx, y + 0.62), 0.2, n=24, fill="#BE123C", color="#4B5563", width=0.9)
        c.segment((tx, y + 0.65), (tx, y + 0.75 + part * 2.35), color="#BE123C", width=2.4)
    x = 0.5 * s
    c.polygon([(x - 1.5, 1.75), (x + 1.5, 1.75), (x + 1.5, 5.35), (x - 1.5, 5.35)], fill="#FFFDF3", color="#A8A29E", width=1.1)
    for k, (t, wide) in enumerate((("calcium", 0.6), ("magnesium", 0.4), ("chloride", 0.35), ("sulfate", 0.45), ("and so on", 0.5))):
        y = 4.98 - 0.52 * k
        c.text((x - 1.35, y), STRUT + t, pos="right")
        c.segment((x + 1.3 - wide, y), (x + 1.3, y), color=ANALYTE, width=2.2)
    c.segment((x - 1.35, 2.58), (x + 1.35, 2.58), color="ink", width=1.0)
    c.text((x - 1.35, 2.2), STRUT + "\\textbf{sum}", pos="right")
    c.segment((x + 0.35, 2.2), (x + 1.3, 2.2), color=ANALYTE, width=3.4)
    lines(c, 0.5 * s, 0.85, ("never dried,", "computed from ions"), color="mutedtext")
    lines(c, 1.5 * s, 0.85, ("most of the water", "in crystals has left"), color="mutedtext")
    lines(c, 2.5 * s, 0.85, ("more water can", "still be inside"), color="mutedtext")
