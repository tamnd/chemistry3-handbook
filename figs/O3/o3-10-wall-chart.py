"""O3, Chapter 10, fig:may-wall. A small wall chart: the partners on one ladder and the cations on the other, which runs the other way."""

from _o3_10 import CATIONS, GREY, IN, NAMES, OUT, PARTNERS, levels, page, partner, tint, words

from chb.figlib import FULL, figure

H = 3.6
MORE = {"4-(dimethylamino)pyridine": "acetonitrile", "DABCO": "acetonitrile"}
IONS = dict(zip(CATIONS, ("H and H", r"two $\mathrm{CH_3}$", r"two $\mathrm{OCH_3}$", "two rings with O", r"two $\mathrm{N(C_6H_5)_2}$", "two morpholine rings"), strict=True))
CALM = (-7.02, -8.22, -8.76, -9.45, -10.04)


def y(n):
    return 1.75 + 6.2 * (n + 6) / 26


@figure("o3-10-wall-chart", size=(FULL, H), kind="graph",
        alt="Two upright ladders. The left one has partners with N, from (Z)-but-2-ene at -2.44 at the bottom to DABCO at 18.80 at the top. The right one has cations with E, from "
            "5.47 at the bottom to -10.04 at the top. A level line joins N = 0 and E = 0.")
def chart(c):
    page(c, FULL, H)
    left, right = 6.0, 8.6
    for x, ink, t in ((left, IN, r"partners, $N$"), (right, OUT, r"cations, $E$")):
        c.segment((x, y(-6)), (x, y(20)), color=ink, width=1.4)
        words(c, x - 0.1 if x == left else x + 0.1, 8.5, t, ink, "left" if x == left else "right")
    for v in range(-5, 21, 5):
        c.segment((left, y(v)), (left + 0.12, y(v)), color=IN, width=0.8)
        words(c, left + 0.2, y(v), f"${v}$", IN, "right")
        c.segment((right, y(v)), (right - 0.12, y(v)), color=OUT, width=0.8)
        words(c, right - 0.2, y(v), f"${-v}$", OUT, "left")
    c.segment((left + 0.85, y(0)), (right - 0.65, y(0)), color="ink", width=0.9, dash="dashed")
    many = {NAMES.get(n, n): p[0][0] for n, p in PARTNERS.items()} | {n: partner(n, m)[0] for n, m in MORE.items()}
    row = sorted((v, n) for n, v in many.items())
    for (v, n), z in zip(row, levels.spread([y(v) for v, _ in row], 0.5), strict=True):
        c.segment((left - 0.15, y(v)), (left, y(v)), color=IN, width=1.6)
        c.path([(left - 0.2, y(v)), (left - 0.5, z)], color=tint(GREY, 0.35), width=0.6)
        words(c, left - 0.58, z, f"{n}\\enspace ${v:.2f}$", "ink", "left")
    row = sorted((-e, e, t) for e, t in IONS.items())
    for (v, e, t), z in zip(row, levels.spread([y(v) for v, _, _ in row], 0.5), strict=True):
        c.segment((right + 0.15, y(v)), (right, y(v)), color=OUT, width=1.6)
        c.path([(right + 0.2, y(v)), (right + 0.5, z)], color=tint(GREY, 0.35), width=0.6)
        words(c, right + 0.58, z, f"${e:.2f}$\\enspace {t}", "ink", "right")
    for e in CALM:
        c.segment((right + 0.15, y(-e)), (right, y(-e)), color=OUT, width=1.6)
    words(c, right + 0.58, y(11.4), "the five calm cations", "mutedtext", "right")
    words(c, right + 0.58, y(11.4) - 0.42, "of the lab on paper", "mutedtext", "right")
    words(c, 7.3, 1.1, r"level line: $N + E = 0$, so $k = 1$ L/(mol s)")
    words(c, 7.3, 0.6, "the partner higher than the cation: quick", IN)
    words(c, 7.3, 0.2, "the partner lower than the cation: slow", OUT)
