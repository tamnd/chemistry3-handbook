"""P5, Chapter 5, fig:hcl-methane. The measured places of the teeth of the band of methane near 3016."""

from _p5_05 import FULL, MARKED, P_COLOUR, R_COLOUR, Frame, base, figure, page, say, says

H = 2.4
R = (3028.84, 3038.58, 3048.25, 3057.79, 3067.30, 3076.74, 3086.02, 3095.22, 3104.36, 3113.42, 3122.46, 3131.39, 3140.20, 3148.95, 3157.61, 3166.20)      # plyler1960, Table 10
P = (2999.10, 2988.27, 2979.00, 2968.67, 2958.20, 2947.92, 2937.34, 2926.86, 2916.36, 2906.72, 2895.18)                                                 # from P(2)


@figure("p5-05-methane-band", size=(FULL, H), kind="spectrum",
        alt="An axis from 2880 to 3180. Eleven dashed teeth on the left, P(12) to P(2), and sixteen solid teeth on the right, R(0) to R(15), all with the same height and about ten apart. In the hole stands a grey bar from 3016 to 3019 with the word needle.")
def draw(c):
    page(c, FULL, H)
    gaps = [b - a for a, b in zip(R, R[1:])] + [a - b for a, b in zip(P, P[1:])]
    assert 8.5 < min(gaps) and max(gaps) < 11.6
    f = Frame(c, (2880, 3180), (0, 1), (0.6, 1.25, 12.8, 4.4))
    for x in P:
        c.segment(f(x, 0), f(x, 0.8), color=P_COLOUR, width=1.5, dash="densely dashed")
    for x in R:
        c.segment(f(x, 0), f(x, 0.8), color=R_COLOUR, width=1.5)
    c.rounded_rect(*f(3016, 0), *f(3019, 1.0), 0.02, color=MARKED, width=0.6, fill=MARKED)
    say(c, *(f(3017.5, 1.0) + (0, 0.3)), "the needle: many lines in one place", pos="center", color=MARKED)
    for x, words, colour in ((P[-1], "P(12)", P_COLOUR), (P[0], "P(2)", P_COLOUR), (R[0], "R(0)", R_COLOUR), (R[-1], "R(15)", R_COLOUR)):
        say(c, *(f(x, 0.8) + (-0.1 if words == "P(2)" else 0.12 if words == "R(0)" else 0, 0.25)), words, pos="center", color=colour, size="footnotesize")
    base(c, f, "place, cm⁻¹", range(2900, 3161, 40))
    says(c, 0.6, 0.3, "measured places; the heights are only drawn", pos="right")
