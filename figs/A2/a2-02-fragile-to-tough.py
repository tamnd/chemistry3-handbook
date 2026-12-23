"""A2, Chapter 2, fig:mas-fragile. The molecular ions of decane, methylbenzene and benzene."""

from _a2_02 import FULL, GREY, MASS, PALE, STRUT, Sheet, figure, molecules, page, record

CARDS = (("DECANE", "decane", "decane", 142, (40, 150), (43, 142), 0.42), ("TOLUENE", "toluene", "methylbenzene", 92, (36, 106), (91,), 0.55),
         ("BENZENE", "benzene", "benzene", 78, (36, 84), (78,), 0.55))


@figure("a2-02-fragile-to-tough", size=(FULL, 3.1), aspect="auto", kind="spectrum",
        alt="Three mass spectra side by side with skeletal formulas above them. Decane, a chain: the molecular ion at 142 has 11 "
            "percent. Methylbenzene, a ring with a short arm: the molecular ion at 92 has 56 percent, beside the base peak at 91. "
            "Benzene, a ring: the molecular ion at 78 is the tallest bar.")
def fragile(c):
    page(c, FULL, 3.1)
    for k, (name, structure, words, whole, (lo, hi), ticks, bond) in enumerate(CARDS):
        x0 = 0.15 + 4.5 * k
        peaks = record(name, 2)
        s = Sheet(c, (x0, x0 + 4.15, 1.1, 4.7), lo, hi, "", ticks, "$m/z$", MASS, gap=0.8)
        for at, h in peaks:
            on = round(at) == whole
            s.bar(at, h / 100, colour=MASS if on else PALE, width=2.6 if on else 1.8)
        h = max(h for at, h in peaks if round(at) == whole)
        s.name(whole, h / 100, f"{h:.0f}\\,\\%", colour=MASS, dx=-0.1 if whole == 142 else 0.4 if whole == 92 else -0.05)
        mol = molecules.structure(f"structures/{structure}.yaml")
        xs, ys = [p[0] for p in mol.xy], [p[1] for p in mol.xy]
        first = mol.xy[0]
        at = (x0 + 2.07 + bond * (first[0] - (max(xs) + min(xs)) / 2), 6.35 + bond * (first[1] - (max(ys) + min(ys)) / 2))
        molecules.skeletal(c, mol, at=at, bond=bond)
        c.text((x0 + 2.07, 7.5), STRUT + words)
        if k:
            c.segment((x0 - 0.18, 0.4), (x0 - 0.18, 7.6), color=GREY, width=0.4)
