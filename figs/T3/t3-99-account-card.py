"""T3, The account card, fig:t3-account-card. The drawing of the volume, and one question with its formula for Chapters 2 to 11."""

from _t3 import GONE, GREY, MASS, page, tint, words

from chb.figlib import FULL, figure

LEFT = [("What share of the atoms arrives?", r"$\mathrm{AE} = \frac{M_\mathrm{product}}{\sum M_\mathrm{in}}$", 3),
        ("How large is the heap?", r"$E = \frac{\mathrm{waste}}{\mathrm{product}}$", 3),
        ("And all that goes in?", r"$\mathrm{PMI} = E + 1$", 3)]
ROWS = [(2, "Is the limit passed?", r"$\mathrm{HQ} = \frac{\mathrm{exposure}}{\mathrm{limit}}$"),
        (4, "How often does a solvent work?", r"$N = \frac{1}{1-r}$"),
        (5, "How much does a side road cost?", r"$\frac{1}{S} - 1$ kg for 1 kg"),
        (6, "What does the drying take?", r"$Q_\mathrm{dry} = \frac{1-w}{w}\cdot 2.59$ MJ/kg"),
        (8, "How much stays in the river?", r"$S_\infty = 1.44\,a\,t_{1/2}$"),
        (9, "What is a yes worth?", r"$\frac{f s}{f s + (1-c)(1-s)}$"),
        (10, "What does it do to the climate?", r"$I = \sum m_i F_i$"),
        (11, "After how many uses does it tie?", r"$n^* = \frac{I_0}{I_1 - I_\mathrm{w}}$")]


@figure("t3-99-account-card", size=(FULL, 3.6), aspect="auto", kind="map",
        alt="A card in two halves. The upper half has three questions with their formulas: the atom economy, the E factor and the PMI, which is E plus one. The lower half has eight questions, each with the number of its chapter and one formula: hazard quotient, turns of a solvent, waste of a side road, heat of drying, store in a river, value of a yes, impact on the climate and break-even number of uses.")
def card(c):
    page(c, FULL, 3.6)
    c.rounded_rect(0.08, 6.35, 13.38, 9.06, 0.14, color="ink", width=1.0, fill=tint(GONE, 0.93))
    c.rounded_rect(0.08, 0.08, 13.38, 6.15, 0.14, color="ink", width=1.0)
    rows = [(n, ask, f, 8.62 - 0.88 * i) for i, (ask, f, n) in enumerate(LEFT)] + [(n, ask, f, 5.78 - 0.76 * i) for i, (n, ask, f) in enumerate(ROWS)]
    for i, (n, ask, formula, y) in enumerate(rows):
        if i not in (0, 3):
            up = 0.44 if i < 3 else 0.38
            c.segment((0.3, y + up), (13.16, y + up), color="light", width=0.7)
        c.circle((0.6, y), 0.22, fill=GONE if i < 3 else MASS if n < 7 else GREY, color="white", width=0.5)
        c.text((0.6, y), rf"\textbf{{{n}}}", size="tiny", color="white", gap=0)
        words(c, 1.1, y, ask, pos="right", gap=0)
        words(c, 8.0, y, formula, pos="right", gap=0)
