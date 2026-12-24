"""O2, Chapter 6, fig:alp-charge-and-cloud. The extra charge and the highest filled cloud of an enolate, from the rough model."""

import numpy as np
from _o2 import CENTRE, POOR, RICH, page, tint
from _o2_01 import ink, say
from _o2_06 import EXTRA, SHELF, S

from chb.figlib import FULL, figure

H = 3.15
NAMES = ("O", "C", "alpha")


def model(h=1.0, k=1.0):
    """The three-atom model O-C-C: the extra charge of each atom and the share of the highest filled pair."""
    e, v = np.linalg.eigh(-np.array([[h, k, 0], [k, 0, 1], [0, 1, 0]]))
    return np.array([1, 1, 1]) - 2 * v[:, 0] ** 2 - 2 * v[:, 1] ** 2, v[:, 1] ** 2


@figure("o2-06-charge-and-cloud", size=(FULL, H), aspect="auto", kind="orbital",
        alt="The same three atoms two times: the alpha carbon, the carbon atom and oxygen. Above, circles for the extra charge: a large red circle at oxygen with -0.79, a small blue one at carbon with +0.09 and a middle red one at the alpha carbon with -0.30. "
            "Below, green circles for the highest filled pair: 0.35 at oxygen, 0.11 at carbon and the largest one, 0.54, at the alpha carbon.")
def maps(c):
    page(c, FULL, H)
    extra, shelf = model()
    for n, q, s in zip(NAMES, extra, shelf, strict=True):
        if abs(q - EXTRA[n]) > 6e-4 or abs(s - SHELF[n]) > 6e-4:
            raise ValueError(f"{n}: {q:.4f} and {s:.4f}")
    b = 1.75
    for y, table, title, more in ((5.75, EXTRA, "extra charge", "most at oxygen"), (2.0, SHELF, "highest filled pair", "most at the alpha carbon")):
        at = {"alpha": np.array([4.3 - S * b, y - b / 2]), "C": np.array([4.3, y]), "O": np.array([4.3 + S * b, y - b / 2])}
        for n, v in table.items():
            colour = CENTRE if table is SHELF else RICH if v < 0 else POOR
            c.circle(at[n], 1.1 * abs(v) ** 0.5, color=colour, width=0.9, fill=tint(colour, 0.72))
        for a, z in (("alpha", "C"), ("C", "O")):
            u = (at[z] - at[a]) / b
            c.segment(at[a] + 0.24 * u, at[z] - 0.24 * u, color="ink", width=1.2)
        for n, v in table.items():
            c.label(at[n], r"\mathrm{O}" if n == "O" else r"\mathrm{C}", pos="center", color=ink("O") if n == "O" else "ink")
            words = f"{v:.2f}" if table is SHELF else f"{v:+.2f}".replace("-", "−")
            where = {"alpha": (-1.0, 0, "left"), "C": (0, 0.6, "center"), "O": (1.15, 0, "right")}[n]
            say(c, at[n][0] + where[0], at[n][1] + where[1], words, pos=where[2])
        say(c, 8.6, y - 0.2, rf"\textbf{{{title}}}", pos="right")
        say(c, 8.6, y - 0.65, more, "mutedtext", "right")
    c.segment((0.3, 3.75), (13.1, 3.75), color="light", width=0.7)
