"""P2, Chapter 13, fig:sea-volume-map. The glass of sea water, and what each chapter of the volume has to say about it."""

from _p2_13 import MARK, shell, tumbler

from chb.figlib import FULL, figure

LEFT = ((1, "No atom of the gas is lost"), (2, "The charges add up to zero"), (3, "Warm water holds less gas"), (4, "The salt does not unmix by itself"),
        (5, "The gas goes in until it is even"), (6, "19 seconds for one half"))
RIGHT = ((7, "The rod must bend: a hill"), (8, "A new proton: the pH"), (9, "Carbonate catches it"), (10, "Does the shell dissolve?"),
         (11, "Fire moved electrons for this gas"), (12, "The ship that sailed for it rusts"))


@figure("p2-13-volume-map", size=(FULL, 2.7), kind="drawing",
        alt="A glass of sea water with a shell in the middle. Around it stand twelve numbers of chapters with what each says about the glass, "
            "from the conservation of atoms in Chapter 1 to the rust of the ship in Chapter 12.")
def volume_map(c):
    tumbler(c, 7.2, 0.3, w=2.7, h=5.0, level=0.78)
    shell(c, 7.2, 0.42, 0.95)
    for side, rows in ((-1, LEFT), (1, RIGHT)):
        for k, (n, words) in enumerate(rows):
            y = 5.2 - 0.95 * k
            x = 7.2 + side * 2.0
            c.circle((x, y), 0.3, n=40, color=MARK, width=1.0, fill="white")
            c.text((x, y), str(n), pos="center", color=MARK)
            c.text((x + side * 0.42, y), words, pos="left" if side < 0 else "right", gap=0)
