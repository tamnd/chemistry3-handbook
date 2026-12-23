"""P3, Chapter 6, fig:gib-four-energies. The four energies, their own variables and the case for each."""

from _p3_06 import BIG, ENTROPY, FREE, GREY, HEAT, STOCK, page, say, tint

from chb.figlib import FULL, figure

H = 2.7
ROWS = (("$U$", r"$S,\ V$", r"$T\,\mathrm{d}S - p\,\mathrm{d}V$", "rigid and without heat: $S$ rises", HEAT),
        ("$H = U + pV$", r"$S,\ p$", r"$T\,\mathrm{d}S + V\,\mathrm{d}p$", "open and without heat: $S$ rises", HEAT),
        ("$A = U - TS$", r"$T,\ V$", r"$-S\,\mathrm{d}T - p\,\mathrm{d}V$", "rigid, in a bath: $A$ falls", FREE),
        ("$G = H - TS$", r"$T,\ p$", r"$-S\,\mathrm{d}T + V\,\mathrm{d}p$", "open, in a bath: $G$ falls", FREE))


@figure("p3-06-four-energies", size=(FULL, H), kind="drawing",
        alt="A table with four rows. U with S and V: T dS minus p dV; a rigid vessel without heat, S rises. H with S and p: T dS plus V dp; an open vessel without heat, S rises. A with T and V: minus S dT minus "
            "p dV; a rigid vessel in a bath, A falls. G with T and p: minus S dT plus V dp; an open vessel in a bath, G falls.")
def four(c):
    page(c, FULL, H)
    xs = (0.2, 3.3, 5.0, 8.4)
    for x, t in zip(xs, ("energy", "own two", "small change", "the case"), strict=True):
        say(c, x, 6.2, t, "mutedtext", "right", gap=0)
    c.segment((0, 5.75), (BIG, 5.75), color=STOCK, width=0.9)
    for k, (name, own, change, case, col) in enumerate(ROWS):
        y = 5.0 - 1.35 * k
        c.rounded_rect(0, y - 0.55, BIG, y + 0.55, 0.1, color=None, fill=tint(col if k > 1 else GREY, 0.9))
        for x, t, tone in zip(xs, (name, own, change, case), (col if k > 1 else "ink", ENTROPY if k < 2 else HEAT, "ink", col if k > 1 else "ink"), strict=True):
            say(c, x, y, t, "ink" if t is own else tone, "right", gap=0)
