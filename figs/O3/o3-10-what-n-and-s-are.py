"""O3, Chapter 10, fig:may-n-and-s. The line of propan-1-amine with N and the slope marked on it."""

from _o3_10 import GREY, IN, OUT, PARTNERS, lgk, num, page, plot, spot, words

from chb.figlib import FULL, figure

H = 2.9
(N, S), _, _ = PARTNERS["propan-1-amine"]


@figure("o3-10-what-n-and-s-are", size=(FULL, H), kind="graph",
        alt="The line of propan-1-amine in water against E. It crosses lg k = 0 at E = -13.33, which is -N. A triangle shows the slope 0.56. The height at E = 0 is 7.5.")
def numbers(c):
    page(c, FULL, H)
    f = plot(c, (1.2, 1.25, 12.4, 6.3), (-16, 2), (-2, 9), range(-16, 3, 2), (-2, 0, 2, 4, 6, 8))
    c.segment(spot(f, -16, 0), spot(f, 2, 0), color=GREY, width=0.9)
    c.segment(spot(f, 0, -2), spot(f, 0, 9), color=GREY, width=0.7)
    f.curve(lambda e: lgk("propan-1-amine", e), -16, 2, color=IN, width=1.5)
    p = spot(f, -N, 0)
    c.circle(p, 0.12, fill=OUT, color=OUT, width=0.6)
    words(c, p[0] - 0.35, p[1] + 0.95, r"here $\lg k = 0$:", OUT)
    words(c, p[0] - 0.35, p[1] + 0.5, f"$E = -N = {-N:.2f}$", OUT)
    a, b = -9.0, -5.0
    p, q = spot(f, a, lgk("propan-1-amine", a)), spot(f, b, lgk("propan-1-amine", b))
    c.segment(p, (q[0], p[1]), color=GREY, width=0.9, dash="dashed")
    c.segment((q[0], p[1]), q, color=GREY, width=0.9, dash="dashed")
    words(c, (p[0] + q[0]) / 2, p[1] - 0.3, "4 steps of $E$", GREY)
    words(c, q[0] + 0.15, (p[1] + q[1]) / 2, f"{4 * S:.1f} up: $s_\\mathrm{{N}} = {S}$", GREY, "right")
    p = spot(f, 0, N * S)
    c.circle(p, 0.09, fill="white", color=IN, width=1.0)
    words(c, p[0] - 0.2, p[1] + 0.35, "height at 0: " + num(N * S, 1), IN, "left")
