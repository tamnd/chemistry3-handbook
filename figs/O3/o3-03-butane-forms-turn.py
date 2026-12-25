"""O3, Chapter 3: butane forms turn."""

from _o3_03 import butane
from _o3_03_draw import FULL, page, axes, EMPTY_INK, end, FULL_INK, np, words, figure


@figure("o3-03-butane-forms-turn", size=(FULL, 3.4), aspect="auto", kind="structure",
        alt="Butane from the end of its middle bond in two forms, above: anti with the two methyl groups at 180 degrees, and "
            "gauche at 62 degrees. Below, the curve of the energy against that angle: 16.5 kilojoules per mole at 0, a valley "
            "of 2.9 near 62, a hill of 15.2 at 120 and zero at 180 degrees.")
def butane_forms_turn(c):
    page(c, FULL, 3.4)
    for x, turn, name in ((3.6, 180, "anti, 180°"), (10.0, 62, "gauche, 62°")):
        end(c, x, 6.65, turn, front=("$\\mathrm{CH_3}$", "H", "H"), back=("$\\mathrm{CH_3}$", "H", "H"), r=0.5, reach=1.2, inks={("f", 0): EMPTY_INK, ("b", 0): EMPTY_INK})
        words(c, x + (2.0 if turn < 90 else 1.5), 5.45, name, pos="right")
    at = axes(c, (1.5, 12.9, 1.15, 4.3), (0, 360), (0, 18), [0, 60, 120, 180, 240, 300, 360], [0, 5, 10, 15], "angle between the methyl groups, degrees", "energy, kJ/mol")
    t = np.linspace(0, 360, 241)
    c.path([at(u, float(butane(u))) for u in t], color=FULL_INK, width=1.6)
    for u, dy, text in ((62, -0.32, "2.9"), (180, 0.35, "0"), (298, -0.32, "2.9"), (120, 0.3, "15.2")):
        p = at(u, float(butane(u)))
        words(c, p[0], p[1] + dy, text, FULL_INK)
