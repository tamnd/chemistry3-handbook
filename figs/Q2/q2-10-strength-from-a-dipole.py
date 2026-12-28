"""Q2, Chapter 10, fig:irn-strength. Two motions of formaldehyde with their arrows: one that moves much charge and one that moves little."""

from _q2_10 import FULL, HYBRID, SMALL, arrows, frame, lines, page, words

from chb.figlib import figure


@figure("q2-10-strength-from-a-dipole", size=(FULL, 2.3), kind="molecule-3d",
        alt="Formaldehyde twice, with arrows on the atoms. Left, the carbon and the oxygen atom move toward each other and the hydrogen atoms swing with "
            "them: 1852 wavenumbers and a strength of 99. Right, both hydrogen atoms rise out of the plane and the carbon atom sinks: 1198 and 1.")
def fig(c):
    page(c, FULL, 2.3)
    turn = frame("formaldehyde", 0, 1, 3)
    w = lines("formaldehyde")
    assert [round(v) for v in (*w[3], *w[0])] == [1852, 99, 1198, 1]
    for x, number, a, b, long in ((3.3, 4, 0, 0, 1.25), (10.2, 1, -25, -72, 1.25)):
        arrows(c, "formaldehyde", number, (x, 3.2), 1.5, a, b, long=long, rotate=turn)
        wave, strength = w[number - 1]
        words(c, x, 0.95, f"{wave:.0f} cm$^{{-1}}$", color=HYBRID)
        words(c, x, 0.35, f"strength {strength:.0f} km/mol", size=SMALL)
    words(c, 3.3, 5.4, "C=O gets shorter")
    words(c, 10.2, 5.4, "the H atoms leave the plane")
