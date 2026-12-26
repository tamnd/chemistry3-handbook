"""O3, Chapter 3: problem propane turns."""

from _o3_03 import BARRIER, height
from _o3_03_draw import FULL, page, axes, BACK, EMPTY_INK, FULL_INK, np, words, figure


@figure("o3-03-problem-propane-turns", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Two curves of the energy against the angle of one methyl group over a full turn, with three hills each. The "
            "solid curve P reaches 12.5, the dashed curve Q reaches 13.8 kilojoules per mole. Lines help to read.")
def problem_propane_turns(c):
    page(c, FULL, 2.4)
    at = axes(c, (1.4, 12.6, 1.15, 5.4), (0, 360), (0, 15), [0, 60, 120, 180, 240, 300, 360], [0, 5, 10, 15], "angle, degrees", "energy, kJ/mol")
    for v in range(1, 16):
        c.segment(at(0, v), at(360, v), color="light", width=0.8 if v % 5 == 0 else 0.4, layer=BACK)
    t = np.linspace(0, 360, 241)
    for name, top, ink, dash, dy in (("P", BARRIER, FULL_INK, "solid", -0.35), ("Q", 13.8, EMPTY_INK, "dashed", 0.25)):
        c.path([at(u, v) for u, v in zip(t, height(t, top))], color=ink, width=1.5, dash=dash)
        words(c, at(120, 0)[0], at(0, top)[1] + dy, name, ink)
