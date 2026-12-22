"""P1, Chapter 7, fig:per-energy-sum. The energy of the photon is the depth of the level plus the energy that is left."""

from _p1_07 import ACC, WARM, tint

from chb.figlib import WIDE, figure

H, C, E = 6.62607015e-34, 299792458.0, 1.602176634e-19
PHOTON = H * C / 58.43e-9 / E
LEFT = 5.46
DEPTH = PHOTON - LEFT
assert round(PHOTON, 2) == 21.22 and round(DEPTH, 2) == 15.76


@figure("p1-07-energy-sum", size=(WIDE, 2.5), kind="energy-profile",
        alt="A step up and a step down. An electron sits 15.76 eV below the line of a free electron at rest. The light "
            "lifts it by 21.22 eV. It ends 5.46 eV above the line, and that is its energy of motion. Drawn to scale.")
def energy_sum(c):
    s = 0.16
    c.segment((0, 0), (9.0, 0), width=0.8, dash="dashed", color="muted")
    c.text((9.1, 0), "free, at rest", pos="right")
    c.segment((0.6, -DEPTH * s), (6.2, -DEPTH * s), width=1.6)
    c.text((9.1, -DEPTH * s), "in the atom", pos="right")
    c.point((2.0, -DEPTH * s), r=3, color=ACC)
    c.arrow((2.0, -DEPTH * s + 0.1), (2.0, LEFT * s - 0.08), color=WARM, width=2.2)
    c.point((2.0, LEFT * s), r=3, color=ACC, hollow=True)
    c.segment((1.4, LEFT * s), (6.2, LEFT * s), width=0.8, color="muted")
    c.label((1.85, -0.75), r"E_\mathrm{photon}", pos="left", color=WARM)
    c.text((1.85, -1.3), "21.22 eV", pos="left", color=WARM)
    c.arrow((5.2, 0), (5.2, -DEPTH * s), both=True, width=0.9)
    c.label((5.3, -1.0), r"E_\mathrm{level}", pos="right")
    c.text((5.3, -1.5), "15.76 eV", pos="right")
    c.arrow((5.2, 0), (5.2, LEFT * s), both=True, width=0.9, color=ACC)
    c.label((5.3, 0.45), r"E_\mathrm{k} = 5.46\ \mathrm{eV}", pos="right", color=ACC)
    c.polygon([(0.6, -DEPTH * s - 0.02), (6.2, -DEPTH * s - 0.02), (6.2, -DEPTH * s - 0.22), (0.6, -DEPTH * s - 0.22)],
              fill=tint("ink", 0.8), color="none", width=0)
    c.view(-0.6, 11.6, -2.95, 1.25)
