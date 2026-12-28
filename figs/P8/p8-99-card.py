"""P8, The card, fig:p8-ten-laws. Ten laws of edges, each with its question, its formula and its chapter."""

from _p8_12 import page, words

from chb.figlib import FULL, figure

INK = {1: "#174F86", 2: "#174F86", 3: "#174F86", 4: "#174F86", 5: "#15803D", 6: "#15803D", 9: "#BE123C", 10: "#4B5563", 11: "#4B5563"}
TOP = [(1, "What does a new edge cost?", r"$\mathrm{d}G = \gamma\,\mathrm{d}A$"),
       (2, "What pushes behind a curved face?", r"$\Delta p = 2\gamma/r$"),
       (2, "How much vapour does a drop need?", r"$\ln(p/p_0) = l_\mathrm{K}/r$"),
       (3, "Which angle does a drop take?", r"$\gamma_\mathrm{sg} = \gamma_\mathrm{sl} + \gamma\cos\theta_\mathrm{c}$"),
       (4, "How crowded is the surface?", r"$\Gamma = -\frac{1}{mRT}\,\frac{\mathrm{d}\gamma}{\mathrm{d}\ln c}$"),
       (5, "Which share of the seats is taken?", r"$\theta = \frac{Kp}{1 + Kp}$"),
       (6, "How much gas sits in layers?", r"$n = \frac{n_\mathrm{m}\,C\,x}{(1 - x)(1 - x + Cx)}$")]
LOW = [(9, "Ball, rod or sheet?", r"$p = \frac{v}{a\,l}$"),
       (10, "How fast does a grain fall?", r"$u = \frac{(\rho_\mathrm{p} - \rho)\,g\,d^2}{18\,\eta}$"),
       (11, "What stands between two grains?", r"$V = 2\pi\varepsilon_\mathrm{r}\varepsilon_0 r\varphi_*^2\,\mathrm{e}^{-h/\lambda_\mathrm{D}} - \frac{A_\mathrm{H}r}{12h}$")]
assert len(TOP) + len(LOW) == 10
STEP = 0.78


@figure("p8-99-card", size=(FULL, 3.26), kind="map",
        alt="A card with ten rows in two boxes. Each row has the number of a chapter, a question and a formula. Upper box: the price of a "
            "new edge, the pressure behind a curved face, the vapour of a small drop, the angle of a drop, the crowd at a surface, the "
            "share of the seats, and gas in layers. Lower box: the packing number, the speed of a fall, and the energy of two grains.")
def views(c):
    page(c, FULL, 3.26)
    y = 8.2
    for rows in (TOP, LOW):
        high = STEP * len(rows)
        c.rounded_rect(0.08, y - high, 13.38, y, 0.14, color="ink", width=1.0)
        for i, (n, ask, formula) in enumerate(rows):
            m = y - (i + 0.5) * STEP
            if i:
                c.segment((0.3, m + STEP / 2), (13.16, m + STEP / 2), color="light", width=0.7)
            c.circle((0.6, m), 0.22, fill=INK[n], color="white", width=0.5)
            c.text((0.6, m), rf"\textbf{{{n}}}", size="tiny", color="white", gap=0)
            words(c, 1.1, m, ask, pos="right", gap=0)
            words(c, 7.4, m, formula, pos="right", gap=0)
        y -= high + 0.3
