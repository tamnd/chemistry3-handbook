"""O1, Chapter 9, fig:eli-problem-shares. SN2 and E2 of four secondary bromides with ethoxide at 25 °C, from the paper of 1948."""

from _o1_09 import GO, IN, page, put_sk, table, tint, words

from chb.figlib import FULL, figure

ROWS = [r for r in table("elimination-1948", "secondary") if r["base"] == "NaOEt"]
assert [r["bromide"] for r in ROWS] == ["2-bromopropane", "2-bromobutane", "2-bromopentane", "3-bromopentane"]


@figure("o1-09-problem-shares", size=(FULL, 2.9), kind="graph",
        alt="Pairs of bars for four bromides, SN2 and E2. 2-Bromopropane 0.058 and 0.237, 2-bromobutane 0.075 and 0.347, 2-bromopentane 0.067 and 0.276, 3-bromopentane 0.054 and 0.401.")
def problem_shares(c):
    page(c, FULL, 2.9)
    base, up = 1.75, 11.0
    for k, r in enumerate(ROWS):
        x = 1.75 + 3.3 * k
        for dx, key, colour, name in ((-0.62, "k_sn2_1e5", IN, "SN2"), (0.62, "k_e2_1e5", GO, "E2")):
            v = float(r[key])
            c.polygon([(x + dx - 0.5, base), (x + dx + 0.5, base), (x + dx + 0.5, base + up * v), (x + dx - 0.5, base + up * v)], fill=tint(colour, 0.6), color="ink", width=0.8)
            c.text((x + dx, base + up * v + 0.28), "$%s$" % r[key])
            if base + up * v > 2.7:
                words(c, x + dx, base + 0.3, name)
            else:
                words(c, x + dx, base + up * v + 0.75, name, colour)
        put_sk(c, r["bromide"], x - (0.65, 0.95, 1.25, 1.25)[k], 0.85, 0.6)
    c.segment((0.3, base), (13.1, base), color="ink", width=0.8)
