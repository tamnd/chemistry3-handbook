"""F3, Chapter 12, fig:awt-lead-from-two-mines. The shares of the four isotopes of lead in the ores of two mines, computed from the
ratios in refs/usgsbelt1984.yaml and refs/usgslead1995.yaml, and the atomic weight that follows."""

from _f3_12 import HEAVY, LEAD_ORES, LIGHT, MEAN, lead_shares, lead_weight, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

SHARES = {name: lead_shares(r) for name, r in LEAD_ORES.items()}


@figure("f3-12-lead-from-two-mines", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="Pairs of bars for the four isotopes of lead, one bar for each mine. Lead-204: 1.5 and 1.2 percent. Lead-206: 23.7 and 28.5. "
            "Lead-207: 22.4 and 19.1. Lead-208: 52.4 and 51.3. The atomic weights of the two leads are 207.219 and 207.169.")
def lead_from_two_mines(c):
    f = ph.Frame(c, (0, 5.4), (0, 60))
    c.path([f(0, 0), f(3.95, 0)], width=0.8)
    for k, a in enumerate((204, 206, 207, 208)):
        for j, ((_, shares), colour) in enumerate(zip(SHARES.items(), (LIGHT, HEAVY), strict=True)):
            x0, h = k + 0.12 + 0.38 * j, 100 * shares[a]
            c.polygon([f(x0, 0), f(x0 + 0.36, 0), f(x0 + 0.36, h), f(x0, h)], fill=tint(colour, 0.6), color=colour, width=0.8)
            c.text(f(x0 + 0.18, h + 2.6), f"{h:.1f}", size="footnotesize", color=colour)
        c.text(f(k + 0.49, -4.5), f"{'²⁰⁴ ²⁰⁶ ²⁰⁷ ²⁰⁸'.split()[k]}Pb")
    c.text(f(0, 57), "percent of the lead atoms", pos="right", gap=0)
    for (name, shares), colour, y in zip(SHARES.items(), (LIGHT, HEAVY), (40, 22), strict=True):
        c.text(f(4.1, y), f"{name} mine", pos="right", gap=0, color=colour)
        c.text(f(4.1, y - 6), f"{lead_weight(shares):.3f}", pos="right", gap=0, color=MEAN)
