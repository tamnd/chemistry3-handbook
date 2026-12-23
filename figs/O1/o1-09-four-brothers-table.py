"""O1, Chapter 9, fig:eli-brothers. The constants of SN2 and E2 with ethoxide at 55 °C, and the shares, from the paper of 1948."""

import math

from _o1_09 import GO, IN, page, put_sk, table, tint, words

from chb.figlib import FULL, figure

ROWS = {r["bromide"]: r for r in table("elimination-1948", "strong-base-55") if r["base_mol_per_L"] == "1 or more"}
NAMES = ("bromomethane", "bromoethane", "2-bromopropane", "2-bromo-2-methylpropane")
assert [ROWS[n]["k_sn2_1e5"] for n in NAMES[1:]] == ["118", "2.1", "small"] and [ROWS[n]["k_e2_1e5"] for n in NAMES[1:]] == ["1.2", "7.6", "50"]


@figure("o1-09-four-brothers-table", size=(FULL, 3.2), kind="graph",
        alt="Four rows. On an axis with powers of ten: bromoethane has 118 for SN2 and 1.2 for E2, 2-bromopropane 2.1 and 7.6, 2-bromo-2-methylpropane no SN2 that can be measured and 50 for E2, "
            "all in units of 0.00001 L/(mol s). Bars of the shares of alkene: 0, 1, 78 and nearly 100 percent.")
def brothers(c):
    page(c, FULL, 3.2)
    x0, x1, r0, r1 = 3.6, 8.6, 9.6, 12.9
    X = lambda k: x0 + (x1 - x0) * math.log10(k) / 2.4 + 0.25
    top, h = 7.05, 1.42
    low = top - 4 * h
    for n in (0, 1, 2):
        c.segment((X(10 ** n), low), (X(10 ** n), top), color=tint("ink", 0.8), width=0.7)
        c.text((X(10 ** n), low - 0.3), "$%d$" % 10 ** n)
    words(c, (x0 + x1) / 2, low - 0.8, r"$k$ in $10^{-5}$ L/(mol s)", "mutedtext")
    words(c, (r0 + r1) / 2, low - 0.3, "of 100 molecules", "mutedtext")
    words(c, X(3), top + 0.45, "SN2", IN)
    words(c, X(30), top + 0.45, "E2", GO)
    words(c, r0, top + 0.45, "ether", IN, "right")
    words(c, r1, top + 0.45, "alkene", GO, "left")
    for i, name in enumerate(NAMES):
        y = top - h * (i + 0.5)
        c.segment((0.1, y - h / 2), (13.2, y - h / 2), color="light", width=0.7)
        put_sk(c, name, 0.9 if i else 1.0, y, 0.6)
        if i == 0:
            c.polygon([(x0 + 0.5, y - 0.5), (x1 - 0.5, y - 0.5), (x1 - 0.5, y + 0.5), (x0 + 0.5, y + 0.5)], fill="white", color=None)
            words(c, (x0 + x1) / 2, y + 0.22, "SN2 is open and fast,", "mutedtext")
            words(c, (x0 + x1) / 2, y - 0.22, "no way to an alkene", "mutedtext")
            share = 0
        else:
            e = float(ROWS[name]["k_e2_1e5"])
            s = None if i == 3 else float(ROWS[name]["k_sn2_1e5"])
            c.circle((X(e), y - 0.12), 0.13, fill=GO, color=None)
            c.text((X(e), y + 0.28), "$%g$" % e, color=GO)
            if s:
                c.circle((X(s), y - 0.12), 0.13, fill=IN, color=None)
                c.text((X(s), y + 0.28), "$%g$" % s, color=IN)
            else:
                c.polygon([(x0 + 0.1, y - 0.5), (x0 + 3.0, y - 0.5), (x0 + 3.0, y + 0.5), (x0 + 0.1, y + 0.5)], fill="white", color=None)
                words(c, x0 + 1.55, y + 0.22, "SN2 too small", IN)
                words(c, x0 + 1.55, y - 0.22, "to measure", IN)
            share = 100 if s is None else 100 * e / (s + e)
        m = r1 - (r1 - r0) * share / 100
        if share < 100:
            c.polygon([(r0, y - 0.3), (m, y - 0.3), (m, y + 0.3), (r0, y + 0.3)], fill=tint(IN, 0.7), color="ink", width=0.7)
        if share > 0:
            c.polygon([(m, y - 0.3), (r1, y - 0.3), (r1, y + 0.3), (m, y + 0.3)], fill=tint(GO, 0.6), color="ink", width=0.7)
        if share < 50:
            c.text(((r0 + m) / 2, y), "$%d$" % round(100 - share))
        elif share < 99:
            c.text(((r0 + m) / 2, y), "$%d$" % round(100 - share))
            c.text(((m + r1) / 2, y), "$%d$" % round(share))
        else:
            words(c, (m + r1) / 2, y, "nearly 100")
