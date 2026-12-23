"""O2, Chapter 3, fig:imi-three-views. Benzaldehyde and propan-1-amine: what you see, what the particles do, what the symbols say."""
# the view of the glass is an expectation from the equation. The amounts, the time and the way to take the water away are left out on purpose

from _o2_03 import FULL, OUT, balls, card, figure, mark, page, ring, sk, tint, words

COLOURS = "real"
H = 2.75


def glass(c, x, y, w, h, drops=False):
    """A plain glass with a clear liquid, and with drops of a second liquid on its floor."""
    c.polygon([(x, y), (x + w, y), (x + w, y + 0.7 * h), (x, y + 0.7 * h)], fill=tint("#6B7280", 0.93), color=None)
    c.path([(x - 0.07, y + h), (x, y + h - 0.1), (x, y), (x + w, y), (x + w, y + h - 0.1), (x + w + 0.07, y + h)], color="ink", width=1.0)
    c.segment((x, y + 0.7 * h), (x + w, y + 0.7 * h), color="muted", width=0.6)
    if drops:
        for u, r in ((0.2, 0.1), (0.42, 0.13), (0.62, 0.09), (0.83, 0.12)):
            c.circle((x + u * w, y + r + 0.03), r, color="muted", width=0.7, fill="white")


@figure("o2-03-three-views-imine", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three fields. What you see: two glasses with a clear liquid each, and below one glass with a clear liquid and small drops of a second "
            "liquid at the bottom. What the particles do: models of benzaldehyde and of propan-1-amine, and below the imine and a water molecule; "
            "the red oxygen atom is in benzaldehyde before and in water after. What the symbols say: the skeletal formulas of benzaldehyde and "
            "propan-1-amine in balance with the imine and water.")
def three_views(c):
    page(c, FULL, H)
    for x0, x1, t in ((0.05, 3.2, "What you see"), (3.35, 9.15, "What the particles do"), (9.3, 13.4, "What the symbols say")):
        card(c, x0, 0.65, x1, 6.9)
        words(c, (x0 + x1) / 2, 0.3, t)
    glass(c, 0.4, 4.4, 1.05, 1.9)
    glass(c, 1.8, 4.4, 1.05, 1.9)
    glass(c, 1.0, 1.35, 1.25, 1.95, drops=True)
    words(c, 1.62, 4.0, "before")
    words(c, 1.62, 1.0, "after")
    balls(c, "benzaldehyde", 4.8, 5.6, 0.31, 0, 0)
    balls(c, "propan-1-amine", 7.85, 5.6, 0.31, 0, 0)
    balls(c, "imine-benzaldehyde-propylamine", 5.45, 2.35, 0.31, 0, 0)
    balls(c, "water", 8.35, 2.35, 0.31, 0, 0)
    words(c, 4.8, 4.35, "benzaldehyde")
    words(c, 7.85, 4.35, "propan-1-amine")
    words(c, 5.45, 1.0, "imine")
    words(c, 8.35, 1.0, "water")
    c.arrow((6.1, 4.0), (6.1, 3.45), width=0.9)
    c.arrow((6.4, 3.45), (6.4, 4.0), width=0.9)
    d = sk(c, "benzaldehyde", 10.55, 5.55, 0.52)
    mark(c, d.at[[a.symbol for a in d.mol.atoms].index("O")], OUT)
    words(c, 11.72, 5.55, "$+$")
    sk(c, "propan-1-amine", 12.63, 5.4, 0.4)
    c.arrow((11.2, 4.35), (11.2, 3.6), width=0.9)
    c.arrow((11.5, 3.6), (11.5, 4.35), width=0.9)
    sk(c, "imine-benzaldehyde-propylamine", 11.35, 2.55, 0.52)
    words(c, 10.85, 1.2, "$+$")
    words(c, 11.6, 1.2, r"$\mathrm{H_2O}$")
    mark(c, (11.77, 1.2), OUT)
    assert ring
