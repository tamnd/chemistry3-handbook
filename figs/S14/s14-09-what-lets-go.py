"""S14, Chapter 9, fig:gec-what-lets-go. Two prices for one molecule of water and one of methane, on one scale."""

from _s14 import page
from _s14_09 import CH, HOLD, OH, WATER, bar, leave

from chb.figlib import FULL, figure

ROWS = (("water", WATER, 2 * OH), ("methane", leave("methane"), 4 * CH))
assert [round(b / a) for _, a, b in ROWS] == [21, 203]


@figure("s14-09-what-lets-go", size=(FULL, 1.95), kind="graph",
        alt="Two pairs of bars on one scale from 0 to 18 electronvolts. Water: 0.456 eV to leave the liquid, 9.60 eV to break all bonds. Methane: 0.085 eV to leave the "
            "liquid, too thin to see well, and 17.2 eV to break all bonds.")
def prices(c):
    page(c, FULL, 1.95)
    x0, k = 2.0, 0.5
    for t in range(0, 19, 3):
        c.segment((x0 + k * t, 0.9), (x0 + k * t, 4.7), color="light", width=0.6)
        c.text((x0 + k * t, 0.65), str(t), size="footnotesize")
    c.text((x0 + 9 * k, 0.2), "price for one molecule (eV)", size="small")
    c.segment((x0, 0.9), (x0, 4.7), width=0.8)
    for (name, small, large), y, words in zip(ROWS, (4.3, 2.3), ("0.456", "0.085"), strict=True):
        c.text((x0 - 0.2, y - 0.3), name, pos="left", gap=0)
        bar(c, x0, y, k * small, colour=HOLD, k=0.0, words=f"{words} to leave the liquid", least=0.03)
        bar(c, x0, y - 0.62, k * large, colour="#475569", words=f"{large:.2f}" if large < 10 else f"{large:.1f}")
        c.text((x0 + 0.15, y - 0.62), "to break all bonds", pos="right", gap=0, size="small")
