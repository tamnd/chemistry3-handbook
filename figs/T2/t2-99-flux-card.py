"""T2, The card with the three fluxes, fig:t2-flux-card. Three laws of one kind, and one question with its formula for Chapters 6 to 12."""

from _t2 import COLOUR, GREY, STILL, flux, page, tint, words

from chb.figlib import FULL, figure

TOP = [("momentum", r"$\tau_\mathrm{s} = -\eta\,\frac{\mathrm{d}u}{\mathrm{d}x}$", r"$\tau_\mathrm{s} = \tfrac{f}{8}\,\rho\bar u^2$", r"$t_L = L^2\rho/2\eta$"),
       ("heat", r"$J_q = -\lambda\,\frac{\mathrm{d}T}{\mathrm{d}x}$", r"$J_q = h\,\Delta T$", r"$t_L = L^2/2a$"),
       ("molecules", r"$J = -D\,\frac{\mathrm{d}c}{\mathrm{d}x}$", r"$J = k\,\Delta c$", r"$t_L = L^2/2D$")]
ROWS = [(6, "What does the pipe cost in pressure?", r"$\Delta p = f\,\frac{L}{d}\,\frac{\rho\bar u^2}{2}$"),
        (7, "How much wall for this heat?", r"$\dot Q = U A\,\Delta T_\mathrm{lm}$"),
        (8, "What leaves one stage?", r"$y = \frac{\alpha x}{1 + (\alpha - 1)x}$"),
        (9, "How many stages at the least?", r"$N_\mathrm{min} = \frac{\ln(\ldots)}{\ln\alpha}$"),
        (10, "Is there enough water to wash?", r"$\Phi = \frac{\dot n_\mathrm{L}}{K\dot n_\mathrm{G}} > 1$"),
        (11, "How long does the filter run?", r"$t = aV^2 + bV$"),
        (12, "What does no machine go below?", r"$W_\mathrm{min} = RT\sum x_i\ln\frac{1}{x_i}$")]


@figure("t2-99-flux-card", size=(FULL, 3.6), kind="map",
        alt="A card in two halves. The upper half has a table for momentum, heat and molecules, each with its arrow: the law with the slope, "
            "the flux from a moving stream, and the time for a way L. The lower half has seven questions, one for each of Chapters 6 to 12, "
            "each with one formula: pressure in a pipe, the area of an exchanger, the equilibrium curve, the fewest stages, the wash "
            "factor, the time of a filtration and the least work.")
def views(c):
    page(c, FULL, 3.6)
    c.rounded_rect(0.08, 5.22, 13.38, 9.06, 0.14, color="ink", width=1.0)
    for i, name in enumerate((["in a layer", "at rest"], ["from a stream", "to a wall"], ["time for", "the way $L$"])):
        words(c, 0.3, 7.65 - 0.95 * i, name, pos="right", colour="mutedtext", gap=0, line=0.36)
    for k, (kind, *cells) in enumerate(TOP):
        x = 4.35 + 3.55 * k
        c.polygon([(x - 1.68, 5.3), (x + 1.68, 5.3), (x + 1.68, 8.98), (x - 1.68, 8.98)], fill=tint(COLOUR[kind], 0.93), color=None)
        words(c, x, 8.68, kind, colour=COLOUR[kind])
        flux(c, (x - 0.9, 8.3), (x + 0.9, 8.3), kind, width=1.5)
        for i, cell in enumerate(cells):
            words(c, x, 7.65 - 0.95 * i, cell)
    c.rounded_rect(0.08, 0.08, 13.38, 5.0, 0.14, color="ink", width=1.0)
    for i, (n, ask, formula) in enumerate(ROWS):
        y = 4.62 - 0.69 * i
        if i:
            c.segment((0.3, y + 0.345), (13.16, y + 0.345), color="light", width=0.7)
        c.circle((0.6, y), 0.22, fill=STILL if n > 7 else GREY, color="white", width=0.5)
        c.text((0.6, y), rf"\textbf{{{n}}}", size="tiny", color="white", gap=0)
        words(c, 1.1, y, ask, pos="right", gap=0)
        words(c, 8.4, y, formula, pos="right", gap=0)
