"""P2, Chapter 9, fig:buf-blood-map. Hydrogencarbonate against pH, with lines of equal carbon dioxide."""

from _p2_09 import KPA, PK_BLOOD, S_KPA, blood

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

# nielsen2022, Table 2, the trial with saline: pH, CO2 (kPa), HCO3- (mmol/L) at rest, after 2, 4 and 6 min of the race,
# and after 2 and 4 min of rest
ROWERS = ((7.42, 5.21, 25.2), (7.34, 4.61, 18.0), (7.24, 4.41, 13.9), (7.17, 4.42, 11.2), (7.10, 3.74, 8.4), (7.10, 3.50, 7.9))
assert max(abs(blood(b, p) - ph) for ph, p, b in ROWERS) < 0.05, [round(blood(b, p), 3) for _, p, b in ROWERS]
LINES = ((13.3, 7.82, "above left"), (40, 7.56, "above left"), (60, 7.45, "above left"))      # mmHg
assert [round(blood(24, m * KPA), 2) for m, *_ in LINES] == [7.87, 7.40, 7.22]


def hco3(ph, mmhg):
    """The hydrogencarbonate (mmol/L) at a pH on the line of one pressure of carbon dioxide."""
    return S_KPA * mmhg * KPA * 10 ** (ph - PK_BLOOD)


@figure("p2-09-blood-map", size=(FULL, 3.3), kind="graph", aspect="auto",
        alt="Hydrogencarbonate from 0 to 40 mmol/L against the pH from 7.0 to 8.0. Three rising curves belong to carbon "
            "dioxide of 1.77, 5.33 and 8.00 kilopascal. A coloured dot sits at pH 7.40 and 24 mmol/L on the middle curve. Six "
            "black dots, the rowers, start near it and go down and to the left to 7.10 and 7.9 mmol/L. A horizontal arrow at "
            "24 goes to pH 7.87 on the curve of 1.77 kilopascal, and a second arrow goes from there down along the curve to 7.40.")
def blood_map(c):
    pl.plot_frame(c, 7.0, 8.0, 0, 40, x="\\mathrm{pH}", y="[\\mathrm{HCO_3^-}]", yunit="mmol/L",
                  xticks=(7.0, 7.2, 7.4, 7.6, 7.8, 8.0), xticklabels=("7.0", "7.2", "7.4", "7.6", "7.8", "8.0"),
                  yticks=(0, 10, 20, 30, 40))
    for m, _, _ in LINES:
        pts = [(7 + k / 200, hco3(7 + k / 200, m)) for k in range(201)]
        c.curve([p for p in pts if p[1] <= 40], color="muted", width=1.2)
        end = [p for p in pts if p[1] <= 40][-1]
        c.label(end if m > 20 else (7.95, 28.5), f"{m * KPA:.2f}\\ \\mathrm{{kPa}}", pos="above" if m > 20 else "left", tick=True, gap=3, color="muted")
    c.arrow((7.415, 24), (7.86, 24), color="accent", width=1.3)
    c.curve([(7.41 + k / 100, hco3(7.41 + k / 100, 13.3)) for k in range(47)], color="accent", width=2.0)
    c.arrow((7.44, hco3(7.44, 13.3)), (7.405, hco3(7.405, 13.3)), color="accent", width=1.3)
    c.curve([(ph, b) for ph, _, b in ROWERS], color="ink", width=0.8)
    c.points([(ph, b) for ph, _, b in ROWERS], color="ink", r=2.6)
    c.point((7.4, 24), color="accent", r=3.4)
    c.text((7.17, 11.2), "rowers", pos="below right", gap=5, tick=True)
    c.text((7.64, 24), "the lungs", pos="above", gap=2, tick=True)
    c.text((7.62, hco3(7.62, 13.3)), "the kidneys", pos="below right", gap=5, tick=True)
