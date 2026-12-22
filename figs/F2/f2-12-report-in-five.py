"""F2, Chapter 12, fig:nbk-report. A short report in five parts."""

from _f2_12 import BACK, CLIPS, FOUND, OK, START, TOTAL, said, title

from chb.figlib import FULL, figure, tint

HIGH = 6.9
PARTS = [("Question", ["Can sand, salt and steel clips be parted with things from a kitchen?"]),
         ("How", ["Clips out with a magnet. Salt into 50 mL of water at 40 °C. Sand onto", "a coffee filter, two rinses of 15 mL each. Dried in the open air", "to constant mass (notebook, p. 23)."]),
         ("Found", None),
         ("Means", ["98 % of the mass came back. The sum does not tell how clean", "each part is: salt that dried in the sand was weighed as sand."]),
         ("Open", ["0.6 g is missing. The first filter and the first dish were not weighed."])]
ROWS = [("", "sand", "salt", "clips", "all"), ("in, g", START["sand"], START["salt"], START["clips"], TOTAL), ("back, g", BACK["sand"], BACK["salt"], CLIPS, FOUND)]


@figure("f2-12-report-in-five", size=(FULL, HIGH / 2.54), kind="drawing",
        alt="A printed report with five parts. " + " ".join(f"{a}: " + (" ".join(b) if b else "in 20.0 g of sand, 10.0 g of salt, 2.0 g of clips, together 32.0 g; back 19.8, 9.6 and 2.0 g, together 31.4 g.") for a, b in PARTS))
def report(c):
    c.view(0, 13.46, 0, HIGH)
    c.polygon([(0.05, 0.05), (13.4, 0.05), (13.4, HIGH - 0.05), (0.05, HIGH - 0.05)], fill="white", width=0.9)
    title(c, 6.73, HIGH - 0.4, "Three parts of a mixture", size="small")
    y = HIGH - 1.0
    for name, lines in PARTS:
        n = len(lines) if lines else 3
        c.polygon([(0.2, y + 0.18 - 0.44 * n), (2.15, y + 0.18 - 0.44 * n), (2.15, y + 0.24), (0.2, y + 0.24)], fill=tint(OK, 0.85), color=None)
        title(c, 0.35, y, name, color=OK, pos="right")
        if lines:
            for s in lines:
                said(c, 2.4, y, s)
                y -= 0.44
        else:
            for j, row in enumerate(ROWS):
                for k, v in enumerate(row):
                    if v != "":
                        said(c, 2.4 if k == 0 else 3.3 + 1.7 * k, y, f"{v:.1f}" if isinstance(v, float) else v, pos="right" if k == 0 else "center")
                y -= 0.44
                if j == 0:
                    c.segment((2.4, y + 0.22), (10.9, y + 0.22), width=0.7)
        y -= 0.24
