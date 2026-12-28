"""Q2, Chapter 3, fig:bas-chloride. The outer cloud of the chloride ion with and without wide functions. Data: data/Q2/set-trials, chloride-cloud.csv."""
from _q2_03 import FULL, HYBRID, SET, STRUT, WIDE, figure, frame, page, table

LINES = (("cc-pvdz", HYBRID, "dashed"), ("cc-pvtz", HYBRID, "solid"), ("aug-cc-pvdz", WIDE, "dashed"), ("aug-cc-pvqz", WIDE, "solid"))


@figure("q2-03-loose-electron-of-an-ion", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A graph with the distance from the nucleus from 150 to 500 picometres to the right and the electrons in a thin shell upwards. Four falling curves. The curves of the two sets without wide functions fall to zero sooner than the curves of the two sets with them.")
def chloride(c):
    page(c, FULL, 2.9)
    data = [r for r in table("set-trials", "chloride-cloud") if 150 <= float(r["distance_pm"]) <= 500]
    top = max(float(r[k]) for r in data for k, _, _ in LINES)
    f = frame(c, (150, 505), (0, 1.05 * top), (1.4, 1.1, 13.2, 6.8))
    f.axes("", "", grid=True, xticks=[200, 300, 400, 500], xticklabels=["200", "300", "400", "500"], yticks=[0, 1, 2] if top > 1.6 else [0, 0.5, 1])
    for i, (k, colour, dash) in enumerate(LINES):
        c.path([f(float(r["distance_pm"]), float(r[k])) for r in data], color=colour, width=1.5, dash=dash)
        c.segment((9.0, 6.3 - 0.5 * i), (9.9, 6.3 - 0.5 * i), color=colour, width=1.7, dash=dash)
        c.text((10.05, 6.3 - 0.5 * i), STRUT + SET[k], pos="right", gap=0, color=colour)
    c.text((0.05, 7.1), STRUT + "electrons for each 53 pm", pos="right", gap=0)
    c.text((7.3, 0.25), STRUT + "distance from the nucleus, pm")
