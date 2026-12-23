"""Q1, Chapter 12, fig:huc-one-letter-four-values. The size of beta from two heats and from two colours."""

from _q1_12 import FULL, GAIN, KINETIC, STRUT, bar, math, page

from chb.figlib import figure

EV = 96.485                 # 1 eV for each molecule, in kJ/mol
PLANCK = 1239.84            # nm for 1 eV
VALUES = (("heat of benzene", 150.3 / 2, 75, GAIN), ("heat of butadiene", 17.0 / (4 * math.sqrt(5) / 2 - 4) , 36, GAIN),
          ("light of ethene", PLANCK / 171 / 2 * EV, 350, KINETIC), ("light of butadiene", PLANCK / 217 / (math.sqrt(5) - 1) * EV, 446, KINETIC))


@figure("q1-12-one-letter-four-values", size=(FULL, 2.4), kind="graph",
        alt="Four horizontal bars for the size of beta: 75 kilojoules per mole or 0.78 electronvolts from the heat of benzene, 36 or 0.37 from the heat of butadiene, 350 or 3.63 from "
            "the light of ethene, and 446 or 4.62 from the light of butadiene.")
def four(c):
    page(c, FULL, 2.4)
    x0, s = 3.6, 7.0 / 446
    for i, (name, v, printed, colour) in enumerate(VALUES):
        y = 5.35 - 1.25 * i
        assert round(v) == printed, (name, v)
        bar(c, x0, y - 0.32, x0 + s * v, y + 0.32, colour, k=0.55)
        c.text((x0 - 0.15, y), STRUT + name, pos="left", gap=0)
        c.label((x0 + s * v, y), rf"{printed}\ \mathrm{{kJ/mol}}", pos="right", gap=4, tick=True)
        inside = v > 200
        c.label((x0 + s * v / 2, y) if inside else (x0 + s * v + 2.15, y), rf"{v / EV:.2f}\ \mathrm{{eV}}", pos="center" if inside else "right", gap=0, tick=True, color="ink" if inside else "muted")
    c.segment((x0, 0.9), (x0, 5.95), color="ink", width=0.9)
    c.text((x0, 0.45), STRUT + "size of", pos="right", gap=0)
    c.label((x0 + 1.05, 0.47), r"\beta", pos="right", gap=0)
