"""O3, Chapter 4, fig:sup-window-each. The windows of four liquids on the ruler of water."""

from _o3_04 import DMSO, GAS, GREY, OUT, WATER, page, pka, ruler, tint, words

from chb.figlib import FULL, figure

H = 2.7
# the walls are those of the table in Section 4.1; None is open
ROWS = (("water", 0, 14, WATER), ("dimethyl sulfoxide", -1.8, 33, DMSO), ("ammonia, liquid", 9.2, 35, GAS), ("acetic acid", None, 4.76, OUT))


@figure("o3-04-window-of-each-solvent", size=(FULL, H), kind="graph",
        alt="Four bars on a ruler of pKa in water. Water from 0 to 14. Dimethyl sulfoxide from -1.8 to 33. Liquid ammonia from 9.2 to about 35. Acetic acid up to 4.76, "
            "with an open left end. Two dashed upright lines stand at HCl, -7.3, and at acetic acid, 4.76.")
def windows(c):
    page(c, FULL, H)
    at = ruler(c, 0.4, 13.0, 1.35, -12, 40, 4, name=r"$\mathrm{p}K_\mathrm{a}$ on the ruler of water")
    for name, v in (("HCl", pka("hydrogen chloride")), ("acetic acid", pka("acetic acid"))):
        c.segment((at(v), 1.35), (at(v), 5.75), color="ink", width=0.9, dash="dashed")
        words(c, at(v), 6.05, f"{name}, ${v:.1f}$" if v < 0 else f"{name}, {v:.1f}")
    for k, (name, a, b, ink) in enumerate(ROWS):
        y = 5.25 - 1.0 * k
        left = at(a) if a is not None else at(-12)
        c.polygon([(left, y - 0.33), (at(b), y - 0.33), (at(b), y + 0.33), (left, y + 0.33)], fill=tint(ink, 0.86), color=None)
        for x, shown in ((left, a is not None), (at(b), True)):
            if shown:
                c.segment((x, y - 0.36), (x, y + 0.36), color=ink, width=1.6)
        for s in (-1, 1):
            c.segment((left, y + s * 0.33), (at(b), y + s * 0.33), color=ink, width=0.7)
        x = {"water": at(9.2), "dimethyl sulfoxide": at(19), "ammonia, liquid": at(22), "acetic acid": at(-1.4)}[name]
        words(c, x, y, name, ink)
    words(c, at(-11.8), 5.25 - 3 - 0.55, "open", GREY, "right")
