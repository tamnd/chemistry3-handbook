"""P4, Chapter 10, fig:whl-run. The same box after 0, 1 and 4 turns of the wheel."""

from _p4_10 import FULL, HIDDEN, card, page, pt

from chb.figlib import figure

START = {"H2": 6, "Br2": 6, "HBr": 0, "Br": 1}


def after(n):
    return {"H2": 6 - n, "Br2": 6 - n, "HBr": 2 * n, "Br": 1}


@figure("p4-10-run-the-chain", size=(FULL, 2.75), kind="particles",
        alt="Three boxes. After 0 turns there are 6 molecules of hydrogen, 6 of bromine, none of hydrogen bromide and one bromine atom. After 1 "
            "turn there are 5, 5 and 2, and one bromine atom. After 4 turns there are 2, 2 and 8, and still one bromine atom.")
def run(c):
    page(c, FULL, 2.75)
    for i, (n, seed) in enumerate(((0, 3), (1, 5), (4, 12))):
        x = 0.05 + 4.6 * i
        now = {s: k for s, k in after(n).items() if k}
        pt.conserved({s: k for s, k in START.items() if k}, now)
        v = pt.box(c, x, 1.9, x + 4.15, 6.3)
        pt.fill(c, v, now, r=0.23, seed=seed, gap=0.12)
        for s, px, py in v.places:
            if s == "Br":
                c.circle((px, py), 0.36, width=1.6, color=HIDDEN)
        c.text((x + 2.08, 6.65), f"{n} turn" + "s" * (n != 1), pos="center")
        c.label((x + 2.08, 1.45), f"{after(n)['H2']}\\,\\mathrm{{H_2}}\\quad {after(n)['Br2']}\\,\\mathrm{{Br_2}}\\quad {after(n)['HBr']}\\,\\mathrm{{HBr}}",
                pos="center")
    card(c, 0.9, 0.15, 12.55, 0.95, HIDDEN)
    pt.molecule(c, (1.6, 0.55), "Br", r=0.23)
    c.circle((1.6, 0.55), 0.33, width=1.6, color=HIDDEN)
    c.text((2.2, 0.55), "one bromine atom, in each of the three boxes", pos="right", gap=0)
