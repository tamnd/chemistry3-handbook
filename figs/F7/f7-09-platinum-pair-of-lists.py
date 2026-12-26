"""F7, Chapter 9, fig:see-platinum. The six lists of platinum complexes with their names and forms."""

from _f7 import page
from _f7_08 import ruler
from _f7_09 import INFRARED, read

from chb.figlib import FULL, figure

ORDER = (3, 5, 4, 1, 2, 6)                                                              # the lists A to F of the lab
HOW = {"infrared bands and nuclear resonance": "bands, resonance", "nuclear resonance and infrared bands": "bands, resonance", "infrared band": "band",
       "infrared bands": "bands", "X-ray structure": "X-rays", "known": "known before"}


@figure("f7-09-platinum-pair-of-lists", size=(FULL, 3.3), kind="graph",
        alt="Six lines over a ruler from 320 to 360 per centimetre. A, complex C3, 347, trans, from the band. B, complex C5, 344 and 339, cis, from the bands. C, complex C4, 354, trans, from X-rays. D, complex C1, 343 and 337, cis, from bands and nuclear resonance. E, complex C2, 345, trans, from bands and nuclear resonance. F, cisplatin, 323, one broad band, cis, known before.")
def lines(c):
    page(c, FULL, 3.3)
    rows = {int(r["list"]): r for r in read("platinum-chlorine", "bands")}
    x = ruler(c, 320, 360, 3.2, 8.9, 0.95, 10)
    c.label((6.05, 0.2), r"\text{wavenumber}\ /\ \mathrm{cm^{-1}}", pos="center", size="small")
    for at, words in ((1.45, "complex"), (6.05, "bands"), (10.05, "form"), (12.0, "known from")):
        c.text((at, 8.0), words, size="small", color="mutedtext")
    for k, n in enumerate(ORDER):
        r, y = rows[n], 6.7 - 1.05 * k
        values = [float(v) for v in r["bands_cm-1"].split()]
        c.text((0.3, y + 0.25), "ABCDEF"[k])
        c.text((1.6, y + 0.25), r["complex"], size="small")
        c.segment((3.2, y), (8.9, y), color="muted", width=0.8)
        for v in values:
            if n == 6:
                c.path([(x(v) - 0.3, y), (x(v), y + 0.55), (x(v) + 0.45, y)], closed=True, color=INFRARED, fill="white", width=1.2)
            else:
                c.segment((x(v), y), (x(v), y + 0.55), color=INFRARED, width=3.0)
            side = -1 if v == min(values) and len(values) > 1 else 1
            c.text((x(v) + side * (0.55 if n == 6 else 0.15), y + 0.32), f"{v:g}", pos="right" if side > 0 else "left", gap=0, size="small", color=INFRARED)
        c.text((10.05, y + 0.25), r["form"])
        c.text((12.0, y + 0.25), HOW[r["decided_by"]], size="small")
        assert n == 6 or len(values) == (1 if r["form"] == "trans" else 2)
