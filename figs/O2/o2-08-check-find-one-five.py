"""O2, Chapter 8, fig:mic-check-one-five. Four products, A to D: which of them has the pattern 1,5?"""

from _o2_08 import ET, FULL, S, chain, fields, figure, general, page, scene

H = 2.7
RING = {1: (0, 1), 2: (S, 0.5), 3: (S, -0.5), 4: (0, -1), 5: (-S, -0.5), 6: (-S, 0.5), 7: (0, 2), 10: (2 * S, -1), 11: (3 * S, -0.5), 12: (3 * S, 0.5), 13: (4 * S, -1), 14: (5 * S, -0.5),
        15: (2 * S, -2), 16: (S, -2.5), 17: (3 * S, -2.5), 18: (4 * S, -2)}
A = "[C:1]1(=[O:7])[CH2:2][CH:3]([CH2:4][CH2:5][CH2:6]1)[CH:10]([C:11](=[O:12])[O:13][CH3:14])[C:15](=[O:16])[O:17][CH3:18]"
C = "[CH3:1][C:2](=[O:20])[CH:3]([C:30](=[O:31])[O:32][CH3:33])[CH2:4][CH2:5][C:6](=[O:60])[CH3:7]"
XC = {1: (-S, -0.5), 2: (0, 0), 20: (0, 1), 3: (S, -0.5), 30: (S, -1.5), 31: (0, -2), 32: (2 * S, -2), 33: (3 * S, -1.5), 4: (2 * S, 0), 5: (3 * S, -0.5), 6: (4 * S, 0), 60: (4 * S, 1), 7: (5 * S, -0.5)}


@figure("o2-08-check-find-one-five", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four molecules. A: a ring of six with C=O, and on the second carbon atom from it a CH group with two CO2Et groups. B: CH3-CH2-CO-CH(CH3)-CO2Et. C: CH3-CO-CH(CO2Et)-CH2-CH2-CO-CH3. D: a chain with an OH and two CH3 groups on one carbon atom, then CH2, then CO-CH3.")
def four(c):
    page(c, FULL, H)
    for name, b in zip("ABCD", fields(c, 2.54 * H, 2, 2), strict=True):
        scene(c, b, name, "")
        x, y = (b[0] + b[2]) / 2 + 0.1, (b[1] + b[3]) / 2
        if name == "A":
            general(c, A, x, y, xy=RING, names={14: "Et", 18: "Et"}, bond=0.62, middle=True)
        elif name == "C":
            general(c, C, x, y, xy=XC, names={33: "Et"}, bond=0.74, middle=True)
        else:
            chain(c, "C C C(=O) C(C) C(=O) O Et" if name == "B" else "C C(O)(C) C C(=O) C", x, y, 0.8, shade=False)
