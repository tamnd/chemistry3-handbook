"""A1, Chapter 4, fig:spc-what-each-does. The four forms of citric acid and what each of them can do, as a table with drawings."""

from _a1_04 import CIT, GREY, PRODUCT, STRUT, form, page, tint

from chb.figlib import FULL, figure

ROWS = (4.55, 3.45, 2.35, 1.25)
COL = (1.65, 4.6, 7.45, 10.0, 12.35)


@figure("a1-04-which-form-does-what", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="A table with one row for each form of citric acid. The columns say how many protons it can give, 3, 2, 1, 0, how many it can take, 0, 1, 2, 3, its "
            "charge, and whether it passes a skin of fat: only the form without a charge does. The form with three charges holds calcium.")
def table(c):
    page(c, FULL, 2.55)
    for x, t in zip(COL, ("form", "protons to give", "protons to take", "charge", "special gift"), strict=True):
        c.text((x, 5.65), STRUT + t, color="mutedtext")
    c.segment((0.1, 5.25), (13.36, 5.25), color="muted", width=0.8)
    for k, y in enumerate(ROWS):
        if k in (0, 3):
            c.polygon([(11.05, y - 0.48), (13.36, y - 0.48), (13.36, y + 0.48), (11.05, y + 0.48)], fill=tint(PRODUCT, 0.86), color=None)
        form(c, 0.55, y, k, 0.22)
        c.text((0.95, y), STRUT + CIT[k], pos="right")
        for j in range(3):
            on, off = j < 3 - k, j < k
            c.circle((COL[1] - 0.45 + 0.45 * j, y), 0.14, n=20, fill="#F6B98A" if on else "white", color="#B45309" if on else "light", width=0.8)
            c.circle((COL[2] - 0.45 + 0.45 * j, y), 0.14, n=20, fill="white", color="#B45309" if off else "light", width=0.8,
                     **({"dash": "dashed"} if off else {}))
        c.text((COL[1] + 0.95, y), str(3 - k))
        c.text((COL[2] + 0.95, y), str(k))
        c.text((COL[3], y), "0" if not k else f"$-{k}$")
        c.segment((0.1, y - 0.55), (13.36, y - 0.55), color="light", width=0.6)
    c.text((12.2, ROWS[0]), STRUT + "passes fat best")
    c.text((12.2, ROWS[3]), STRUT + "holds " + r"$\mathrm{Ca^{2+}}$")
    for y in ROWS[1:3]:
        c.text((12.2, y), STRUT + "gives and takes", color=GREY)
    c.text((6.73, 0.3), STRUT + "Filled circle: a proton that is still there. Dashed circle: an empty place for one.", color="mutedtext")
