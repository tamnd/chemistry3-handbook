"""F7, Chapter 9, fig:see-lists. The measured lists of the two labs, with no hints."""

from _f7 import page
from _f7_08 import formula, square, tint
from _f7_09 import INFRARED, RAMAN, read, seen

from chb.figlib import FULL, figure

ORDER = (3, 5, 4, 1, 2, 6)                                                              # the same as in fig:see-platinum


@figure("f7-09-lab-measured-lists", size=(FULL, 3.2), kind="drawing",
        alt="The measured lists. Carbon dioxide: infrared 667.38 and 2349.16, Raman 1285.4 and 1388.15. Sulfur hexafluoride: infrared 615.5 and 947.5, Raman 525, 641.7 and 773.5. Platinum complexes in the infrared: A 347. B 344 and 339. C 354. D 343 and 337. E 345. F 323, one broad band, powder.")
def lists(c):
    page(c, FULL, 3.2)
    for k, name in enumerate(("CO2", "SF6")):
        x = 0.25 + 6.6 * k
        square(c, (x, 4.55), (x + 6.35, 7.85), color="muted", fill="white", width=1.0)
        c.label((x + 0.8, 7.3), formula(name), pos="center")
        for j, (words, values, color) in enumerate(zip(("infrared", "Raman"), seen(name), (INFRARED, RAMAN), strict=True)):
            y = 6.45 - 1.05 * j
            square(c, (x + 0.2, y - 0.4), (x + 6.15, y + 0.4), color=None, fill=tint(color, 0.88))
            c.text((x + 0.35, y), words, pos="right", gap=0, size="small", color=color)
            for i, v in enumerate(values):
                c.text((x + 2.55 + 1.4 * i, y), f"{v:g}")
    square(c, (0.25, 0.3), (13.2, 4.2), color="muted", fill="white", width=1.0)
    c.text((6.73, 3.75), "two chlorine atoms on platinum, infrared", size="small", color=INFRARED)
    rows = {int(r["list"]): r for r in read("platinum-chlorine", "bands")}
    for k, n in enumerate(ORDER):
        x, y = 1.0 + 4.3 * (k % 3), 2.75 - 1.35 * (k // 3)
        c.text((x, y), "ABCDEF"[k])
        c.text((x + 0.6, y), ",  ".join(rows[n]["bands_cm-1"].split()), pos="right", gap=0)
        if n == 6:
            c.text((x + 0.6, y - 0.55), "broad, powder", pos="right", gap=0, size="small", color="mutedtext")
