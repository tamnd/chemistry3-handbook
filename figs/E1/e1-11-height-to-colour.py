"""E1, Chapter 11, fig:led-height-to-colour. Four steps, each with the wavelength 1240 divided by its height in eV."""

from _e1 import page
from _e1_11 import HC, LIGHT, box, electron, photon, words

from chb.figlib import FULL, figure, tint

STEPS = ((2.76, "blue"), (2.34, "green"), (1.9, "red"), (1.3, None))
assert [round(HC / e) for e, _ in STEPS] == [449, 530, 653, 954]


@figure("e1-11-height-to-colour", size=(FULL, 2.55), kind="energy-profile",
        alt="Four steps of different height with an electron that falls down each. 2.76 eV gives 449 nm, blue. 2.34 eV gives 530 nm, green. 1.9 eV gives 653 nm, "
            "red. 1.3 eV gives 954 nm, which no eye can see.")
def heights(c):
    page(c, FULL, 2.55)
    base, u = 1.6, 1.4
    for k, (e, name) in enumerate(STEPS):
        x = 0.35 + 3.35 * k
        col = LIGHT[name] if name else "#6B7280"
        box(c, x, base - 0.22, x + 1.35, base, fill=tint(col, 0.6), color=col)
        box(c, x, base + u * e, x + 1.35, base + u * e + 0.22, fill=tint(col, 0.6), color=col)
        electron(c, (x + 0.4, base + u * e + 0.11), 0.15)
        c.arrow((x + 0.4, base + u * e - 0.1), (x + 0.4, base + 0.05), color="ink", width=1.3)
        c.text((x + 0.55, base + u * e - 0.45), f"{e} eV", pos="right", gap=0)
        photon(c, (x + 0.6, base + 0.75), (x + 2.35, base + 0.75), col, waves=4)
        words(c, x + 1.25, 0.72, [f"{HC / e:.0f} nm", name or "not visible"])
