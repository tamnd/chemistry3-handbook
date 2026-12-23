"""P4, Chapter 6, fig:nev-n2o5-three-steps. The three steps with their constants at 25 °C and 1 bar."""

from _p4_06 import FULL, back_and_forth, card, HIDDEN, mol, page, tint

from chb.figlib import figure

from chb.figlib import particles as pt

assert pt.conserved({"N2O5": 1}, {"NO2": 1, "NO3": 1}) and pt.conserved({"NO2": 1, "NO3": 1}, {"NO": 1, "O2": 1, "NO2": 1}) and pt.conserved({"NO": 1, "NO3": 1}, {"NO2": 2})


@figure("p4-06-n2o5-three-steps", size=(FULL, 2.95), kind="mechanism",
        alt="Three rows of small models. One: N2O5 opens to NO2 and NO3 with 0.044 per second and closes with 7.5 times ten to the 8 litres per mole and "
            "second. Two: NO2 and NO3 give NO, O2 and NO2, rare. Three: NO and NO3 give two NO2, at once. Each NO3 stands in a purple field.")
def three(c):
    page(c, FULL, 2.95)
    ys = (6.25, 3.75, 1.25)
    rows = (([("N2O5", 1.9)], [("NO2", 8.0), ("NO3", 10.6)]), ([("NO2", 1.3), ("NO3", 3.6)], [("NO", 8.0), ("O2", 10.1), ("NO2", 12.3)]),
            ([("NO", 1.3), ("NO3", 3.6)], [("NO2", 8.0), ("NO2", 10.6)]))
    names = {"N2O5": "\\mathrm{N_2O_5}", "NO2": "\\mathrm{NO_2}", "NO3": "\\mathrm{NO_3}", "NO": "\\mathrm{NO}", "O2": "\\mathrm{O_2}"}
    for i, (y, (left, right)) in enumerate(zip(ys, rows, strict=True)):
        c.label((0.25, y), str(i + 1), pos="center", color="muted")
        for side in (left, right):
            for k, (s, x) in enumerate(side):
                if s == "NO3":
                    card(c, x - 0.72, y - 0.95, x + 0.72, y + 0.78, color=HIDDEN, fill=tint(HIDDEN, 0.88))
                mol(c, (x, y + 0.08), s, 0.24)
                c.label((x, y - 0.68), names[s], pos="center")
                if k:
                    c.label(((side[k - 1][1] + x) / 2, y), "+", pos="center")
        if i == 0:
            back_and_forth(c, 4.7, 6.7, y)
        else:
            c.arrow((4.8, y), (6.7, y))
    c.label((5.7, ys[0] + 0.5), "0.044/\\mathrm{s}", pos="center", tick=True)
    c.label((5.7, ys[0] - 0.55), "7.5\\times10^8\\,\\mathrm{L/(mol\\,s)}", pos="center", tick=True)
    c.text((5.72, ys[1] + 0.4), "rare", pos="center")
    c.text((5.72, ys[2] + 0.4), "at once", pos="center")
