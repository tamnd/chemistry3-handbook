"""P1, Chapter 8, fig:pul-sodium-lifted. The outer electron of sodium in 3s, 3p and 3d, against one proton alone."""

from _p1_08 import FIRST, LEFT, PULL, RYDBERG

from chb.figlib import FULL, figure

COLOURS = "real"                       # the yellow arrow is the light of sodium
UP_P, UP_D = 2.1037, 3.6169            # eV above 3s: 3p (mean of 2.1023 and 2.1044) and 3d, NIST ASD
DEPTH = {"3s": FIRST["Na"], "3p": FIRST["Na"] - UP_P, "3d": FIRST["Na"] - UP_D}
ALONE = RYDBERG / 9
assert [f"{e:.2f}" for e in DEPTH.values()] == ["5.14", "3.04", "1.52"] and f"{ALONE:.2f}" == "1.51"


@figure("p1-08-sodium-lifted", size=(FULL, 2.8), kind="energy-profile",
        alt="Levels of the outer electron of sodium below a line for the free electron. 3s lies 5.14 electronvolts deep, 3p "
            "3.04 and 3d 1.52. A dashed line at 1.51 shows a single electron with n = 3 around one proton. It lies on the "
            "level 3d. A yellow arrow of 2.10 electronvolts goes down from 3p to 3s.")
def lifted(c):
    k = 0.98
    c.path([(0, 0), (11.2, 0)], color="muted", width=0.8, dash="dashed")
    c.text((0, 0), "the electron is free", pos="above right", gap=3)
    c.path([(0, -k * ALONE), (11.2, -k * ALONE)], color=PULL, width=0.8, dash="dashed")
    c.text((0, -k * ALONE), "one proton alone, n = 3: 1.51 eV", pos="above right", gap=3, color=PULL)
    for x, (name, e) in zip((1.2, 4.6, 8.0), DEPTH.items(), strict=True):
        c.segment((x, -k * e), (x + 2.0, -k * e), color="ink", width=2.0)
        c.label((x - 0.1, -k * e), rf"\mathrm{{{name}}}", pos="left", gap=3) if name != "3d" else c.label(
            (x + 1.0, -k * e), r"\mathrm{3d}", pos="below", gap=4)
        if name != "3d":
            c.label((x + 2.1, -k * e), rf"{e:.2f}\ \mathrm{{eV}}", pos="right", gap=3)
    c.label((10.15, -k * DEPTH["3d"]), r"1.52\ \mathrm{eV}", pos="below right", gap=4)
    c.arrow((5.0, -k * DEPTH["3p"] - 0.05), (3.0, -k * DEPTH["3s"] + 0.06), color="#C98A00", width=2.4)
    c.text((4.3, -k * 4.2), "yellow light, 2.10 eV", pos="right", gap=4, color="#8A5F00")
    c.text((8.0, -k * 4.75), "Less and less of the cloud", pos="right", gap=0, color=LEFT, size="footnotesize")
    c.text((8.0, -k * 5.15), "comes inside, from 3s to 3d.", pos="right", gap=0, color=LEFT, size="footnotesize")
