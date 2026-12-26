"""O3, Chapter 4, fig:sup-summary. Four acids, three places, twelve numbers."""

from _o3_04 import DMSO, GAS, GREY, WATER, gas, molecules, page, pka, put, show, tint, words

from chb.figlib import FULL, figure

H = 3.3
ROWS = (("acetic acid", "acetic-acid"), ("phenol", "phenol"), ("methanol", "methanol"), ("tert-butanol", "2-methylpropan-2-ol"))


@figure("o3-04-summary-three-places", size=(FULL, H), kind="structure",
        alt="A table of four acids and three places. Acetic acid: 4.8, 12.6, 1457. Phenol: 10.0, 18.0, 1462. Methanol: 15.5, 29.0, 1597. tert-Butanol: 19.2, 32.2, 1568. A bar "
            "in each cell is as long as the distance from the best of the four. In the gas methanol has the longest bar, in the liquids tert-butanol.")
def table(c):
    page(c, FULL, H)
    xs = (5.7, 8.35, 11.0)
    heads = (("in water", r"$\mathrm{p}K_\mathrm{a}$", WATER, lambda a: pka(a), 1), ("in DMSO", r"$\mathrm{p}K_\mathrm{a}$(DMSO)", DMSO, lambda a: pka(a, "dmso"), 1),
             ("in the gas", r"$\Delta H_\mathrm{acid}$, kJ/mol", GAS, lambda a: gas(a)[0], 0))
    top, step = 6.75, 1.62
    for x, (t, u, ink, value, digits) in zip(xs, heads, strict=True):
        words(c, x + 1.2, 7.85, t, ink)
        words(c, x + 1.2, 7.3, u, ink)
        vs = [value(a) for a, _ in ROWS]
        for k, v in enumerate(vs):
            y = top - step * (k + 0.5)
            words(c, x + 1.2, y + 0.3, f"{v:.{digits}f}")
            w = 2.1 * (v - min(vs)) / (max(vs) - min(vs))
            c.segment((x + 0.15, y - 0.28), (x + 2.25, y - 0.28), color=tint(GREY, 0.6), width=0.6)
            if w > 0.01:
                c.polygon([(x + 0.15, y - 0.41), (x + 0.15 + w, y - 0.41), (x + 0.15 + w, y - 0.15), (x + 0.15, y - 0.15)], fill=tint(ink, 0.45), color=ink, width=0.6)
    for k, (a, record) in enumerate(ROWS):
        y = top - step * (k + 0.5)
        c.segment((0.1, y + step / 2), (13.36, y + step / 2), color=tint(GREY, 0.4), width=0.6)
        mol = molecules.structure(f"structures/{record}.yaml")
        kw = {"letters": "all"} if a == "methanol" else {}
        put(c, lambda cc, p, mol=mol, kw=kw: molecules.skeletal(cc, mol, p, bond=0.54, **kw), 0.45, y)
        words(c, 5.4, y, show(a), pos="left")
