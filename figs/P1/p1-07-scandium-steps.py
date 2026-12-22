"""P1, Chapter 7, fig:per-scandium-steps. The low states of the ions and the atom of scandium, by configuration.
Levels of the NIST Atomic Spectra Database: the lowest level of each configuration, counted from the ground state."""

from _p1_07 import ACC, WARM

from chb.figlib import WIDE, figure

STATES = (("Sc^{2+}", "19 electrons", ((0.0, r"3\mathrm{d}^1"), (3.17, r"4\mathrm{s}^1"))),
          ("Sc^{+}", "20 electrons", ((0.0, r"3\mathrm{d}^1\,4\mathrm{s}^1"), (0.60, r"3\mathrm{d}^2"), (1.46, r"4\mathrm{s}^2"))),
          ("Sc", "21 electrons", ((0.0, r"3\mathrm{d}^1\,4\mathrm{s}^2"), (1.43, r"3\mathrm{d}^2\,4\mathrm{s}^1"))))


@figure("p1-07-scandium-steps", size=(WIDE, 2.5), kind="energy-profile",
        alt="Three ladders. For the ion with charge 2+, 3d1 is lowest and 4s1 is 3.17 eV higher. For the ion with charge 1+, 3d1 4s1 is lowest, "
            "3d2 is 0.60 eV and 4s2 1.46 eV higher. For the atom, 3d1 4s2 is lowest and 3d2 4s1 is 1.43 eV higher. Drawn to scale.")
def scandium_steps(c):
    s = 0.95
    for i, (name, count, levels) in enumerate(STATES):
        x = 4.1 * i
        for e, conf in levels:
            c.segment((x, s * e), (x + 1.3, s * e), width=2.0 if e == 0 else 1.3, color=ACC if e == 0 else "ink")
            c.label((x + 1.4, s * e), conf, pos="right", color=ACC if e == 0 else "ink")
            if e:
                c.text((x - 0.1, s * e), f"{e:.2f}", pos="left", size="small")
        c.label((x + 0.9, -0.45), rf"\mathrm{{{name}}}", pos="center")
        c.text((x + 0.9, -0.95), count, pos="center", size="small")
    c.arrow((-1.35, 0), (-1.35, 3.1), width=0.8)
    c.text((-1.35, 3.5), "energy (eV)", pos="center")
    c.point((-1.35, 0), r=0.8, color=WARM)
    c.view(-2.2, 11.6, -1.2, 3.8)
