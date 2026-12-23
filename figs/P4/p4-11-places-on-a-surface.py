"""P4, Chapter 11, fig:hel-places-on-a-surface. The same 44 places at three pressures."""

from _p4_11 import FULL, full, np, page, tray

from chb.figlib import figure

PANELS = ((0.1, 4), (1, 22), (10, 40))
assert all(round(44 * full(x)) == n for x, n in PANELS) and [round(100 * full(x)) for x, _ in PANELS] == [9, 50, 91]
ORDER = np.random.default_rng(11).permutation(44)


@figure("p4-11-places-on-a-surface", size=(FULL, 1.55), kind="particles",
        alt="Three pieces of a surface with 44 places each, four rows of eleven. In the first picture 4 places have a guest, in the second 22, in "
            "the third 40.")
def places(c):
    page(c, FULL, 1.55)
    for i, (x, n) in enumerate(PANELS):
        taken = set(ORDER[:n].tolist())
        rows = ["".join("A" if 11 * j + k in taken else "." for k in range(11)) for j in range(4)]
        x0 = 0.1 + 4.55 * i
        tray(c, x0, 3.0, rows, 0.38, letters=False)
        c.label((x0 + 2.09, 3.5), f"Kp = {x:g}", pos="center")
        c.text((x0 + 2.09, 0.85), f"{n} of 44 are taken", pos="center", color="muted")
