"""T2, Chapter 3, fig:cdc-three-laws-second-card. The same drawing for momentum, heat and molecules, with the three laws under it."""

from _t2 import MOLECULES, MOMENTUM, slice_
from _t2_03 import BACK, FULL, HEAT, MOLECULES, MOMENTUM, falls, figure, graph, page, tint, words


@figure("t2-03-three-laws-second-card", size=(FULL, 3.1), kind="graph",
        alt="Three cards of the same form. Each has a thin slice of a layer with an arrow in and an arrow out, and a line that falls "
            "to the right. The first is for momentum, the second for heat and the third for molecules, each with its law.")
def views(c):
    page(c, FULL, 3.1)
    rows = (("momentum", MOMENTUM, "speed", r"$\tau_\mathrm{s} = -\eta\,\dfrac{\mathrm dv}{\mathrm dx}$", "Chapter 2"),
            ("heat", HEAT, "temperature", r"$J_q = -\lambda\,\dfrac{\mathrm dT}{\mathrm dx}$", "this chapter"),
            ("molecules", MOLECULES, "concentration", r"$J = -D\,\dfrac{\mathrm dc}{\mathrm dx}$", "Chapters 1 and 4"))
    for i, (kind, ink, axis, law, home) in enumerate(rows):
        x = 0.25 + 4.45 * i
        hot = kind == "heat"
        c.rounded_rect(x, 0.2, x + 4.15, 7.6, 0.15, color=ink, width=1.8 if hot else 0.8, fill=tint(ink, 0.97), layer=BACK)
        words(c, x + 2.07, 7.15, kind, colour=ink)
        slice_(c, x + 0.45, 3.0, 3.25, 3.1, kind, axis=axis)
        words(c, x + 2.07, 1.65, law)
        words(c, x + 2.07, 0.6, home, colour="mutedtext")
