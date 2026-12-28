"""E3, Chapter 7, fig:oil-quiet-radical. The places of the single electron in the ring part of vitamin E, and in a radical RO."""

from _e3_07 import FULL, GUARD, H, INK, RAD, atom, bond, draw, figure, letter, page, panel, spin, tint, words


@figure("e3-07-quiet-radical", size=(FULL, 2.35), aspect="auto", kind="structure",
        alt="Left, a radical RO with its red dot at the oxygen atom. Right, four drawings of a benzene ring with an oxygen atom "
            "above and an OR group below, joined by double-headed arrows. The red dot is on the oxygen atom, on a ring atom beside "
            "it on the left, on the ring atom opposite, and on a ring atom beside it on the right.")
def quiet(c):
    page(c, FULL, 2.35)
    panel(c, 0.15, 0.25, 2.75, 5.75, RAD)
    panel(c, 3.0, 0.25, 13.3, 5.75, GUARD)
    atom(c, 1.3, 3.3, "RO")
    spin(c, 1.66, 3.3, 0.09)
    words(c, 1.45, 0.75, "one place")
    words(c, 8.15, 0.75, "four places, so less energy")
    xy = {1: (0, 2), 2: (0, 1), 3: (H, 0.5), 4: (H, -0.5), 5: (0, -1), 6: (-H, -0.5), 7: (-H, 0.5), 8: (0, -2), 9: (H, -2.5)}
    forms = (("[CH3:1][C:2]1=[CH:3][CH:4]=[C:5]([O:8][CH3:9])[CH:6]=[CH:7]1", 1), ("[O:1]=[C:2]1[CH:3]=[CH:4][C:5]([O:8][CH3:9])=[CH:6][CH2:7]1", 7),
             ("[O:1]=[C:2]1[CH:3]=[CH:4][CH:5]([O:8][CH3:9])[CH:6]=[CH:7]1", 5), ("[O:1]=[C:2]1[CH2:3][CH:4]=[C:5]([O:8][CH3:9])[CH:6]=[CH:7]1", 3))
    for k, (smiles, single) in enumerate(forms):
        x, s = 4.25 + 2.55 * k, 0.72
        at = draw(c, smiles, xy, x, 3.35 + 2 * s, bond=s)[1]
        p = at(single)
        if single == 1:
            letter(c, p, "O", back=tint(GUARD, 0.94))
        dx, dy = {1: (0.26, 0.0), 7: (-0.2, 0.12), 5: (0.2, -0.14), 3: (0.2, 0.12)}[single]
        spin(c, p[0] + dx, p[1] + dy, 0.09)
        if k:
            c.arrow((x - 1.65, 3.35), (x - 0.95, 3.35), color=INK, both=True)
