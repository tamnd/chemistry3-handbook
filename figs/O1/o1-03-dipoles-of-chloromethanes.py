"""O1, Chapter 3, fig:whe-dipoles. The measured dipole moments of methane and the four chloromethanes, from data/P1/dipoles-1967."""

from _o1_03 import molecules, page, table_of, words

from chb.figlib import FULL, figure, models
from chb.figlib import physics as ph

COLOURS = "real"
MOMENT = {r["name"]: float(r["dipole_D"]) for r in table_of("data/P1/dipoles-1967/extract/dipoles.csv")}
MODELS = {"methane": molecules.structure("structures/methane.yaml"), "chloromethane": molecules.structure("structures/chloromethane.yaml"),
          "dichloromethane": molecules.structure("structures/dichloromethane.yaml"), "trichloromethane": molecules.structure("structures/trichloromethane.yaml"),
          "tetrachloromethane": molecules.structure("structures/tetrachloromethane.yaml")}
Y = [MOMENT[n] for n in MODELS]
assert Y == [0, 1.87, 1.60, 1.01, 0]


@figure("o1-03-dipoles-of-chloromethanes", size=(FULL, 2.7), kind="graph",
        alt="A graph of the dipole moment in debye against the number of chlorine atoms on one carbon, with a small model above each point. Methane has 0, "
            "chloromethane 1.87, dichloromethane 1.60, trichloromethane 1.01 and tetrachloromethane 0.")
def dipoles(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (-0.4, 4.4), (0, 2), box=(1.6, 1.2, 12.6, 4.6))
    f.axes(x="", y="", xticks=[0, 1, 2, 3, 4], yticks=[0, 0.5, 1, 1.5, 2])
    words(c, 0.5, 5.2, "dipole moment in D", "ink", "right")
    words(c, 7.1, 0.35, "chlorine atoms on the carbon atom", "mutedtext")
    c.polyline([f(k, y) for k, y in enumerate(Y)], color="muted", width=0.9)
    for k, (mol, y) in enumerate(zip(MODELS.values(), Y, strict=True)):
        x, yy = f(k, y)
        c.circle((x, yy), 0.1, fill="ink", color="white", width=0.6)
        words(c, x + (0.2 if k else -0.42), yy + 0.32, f"{y:.2f}" if y else "0", "ink", "right")
        models.molecule(c, mol, 25, 15, 0.26, (x, 5.95))
