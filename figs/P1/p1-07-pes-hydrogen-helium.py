"""P1, Chapter 7, fig:per-pes-hydrogen-helium. The spectra of hydrogen atoms and of helium. Drawn from two numbers."""

from _p1_07 import LEVELS, spectrum

from chb.figlib import WIDE, figure


@figure("p1-07-pes-hydrogen-helium", size=(WIDE, 2.5), kind="spectrum",
        alt="Two spectra under one axis. Hydrogen has one peak at 13.6 eV. Helium has one peak at 24.6 eV with twice the "
            "area.")
def pes_hydrogen_helium(c):
    assert LEVELS["He"]["1s"][0] / LEVELS["H"]["1s"][0] < 2
    for y, s, name in ((3.2, "H", "hydrogen"), (0, "He", "helium")):
        spectrum(c, s, (0, y, 8.4, y + 2.6), lo=5, hi=100, top=2.9, ticks=(100, 50, 20, 10, 5), axis=s == "He", s=0.014)
        c.text((0.1, y + 1.7), f"{name}, {1 if s == 'H' else 2} electron{'s' if s == 'He' else ''}", pos="right")
    c.view(-0.4, 8.8, -1.35, 5.9)
