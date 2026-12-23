"""P3, Chapter 3, fig:tab-account. The account of a flame that loses nothing."""

from _p3_03 import COLD, H, HEAT, MATTER, STOCK, flame, page, words
from _p3_border import blocked, border, crossing

from chb.figlib import FULL, figure

GIVEN, AIR = 802.3, 7.52


def taken(T):
    return H("CO2", T) + 2 * H("H2O", T) + AIR * H("N2", T)


@figure("p3-03-flame-account", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A dashed border with a flame inside. From the left enter methane, oxygen and nitrogen at 298 K. To the right leave carbon dioxide, steam and the same nitrogen "
            "at 2327 K. A heat arrow at the top is blocked: q is zero.")
def account(c):
    page(c, FULL, 2.6)
    lo, hi = 2000.0, 3000.0
    while hi - lo > 0.01:
        m = (lo + hi) / 2
        lo, hi = (m, hi) if taken(m) < GIVEN else (lo, m)
    assert abs(lo - 2327) < 1.5
    s = border(c, 6.73, 3.0, 3.6, 3.2)
    flame(c, 6.73, 2.35, 1.6, COLD, "#BFDBFE")
    words(c, 6.73, 1.95, "802.3 kJ stay inside", HEAT, size="footnotesize")
    crossing(c, s, "left", "matter", 1, words="", length=1.2)
    crossing(c, s, "right", "matter", -1, words="", length=1.2)
    blocked(c, s, "top", "heat")
    for x, lines, T, col in ((1.75, (r"$\mathrm{CH_4}$", r"$2\,\mathrm{O_2}$", r"$7.52\,\mathrm{N_2}$"), "298 K", COLD),
                             (11.7, (r"$\mathrm{CO_2}$", r"$2\,\mathrm{H_2O}$", r"$7.52\,\mathrm{N_2}$"), "2327 K", HEAT)):
        for k, t in enumerate(lines):
            c.text((x, 4.1 - 0.62 * k), t, gap=0, color="ink" if k < 2 else MATTER)
        words(c, x, 1.95, T, col)
    words(c, 1.75, 5.0, "cold gas", STOCK)
    words(c, 11.7, 5.0, "hot gas", STOCK)
    c.text((6.73, 0.6), r"$\Delta H = 0$\strut{} from the cold gas to the hot gas", color="mutedtext", gap=0)
