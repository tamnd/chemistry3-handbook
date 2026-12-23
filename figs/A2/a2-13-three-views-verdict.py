"""A2, Chapter 13, fig:wrg-three-views. A list of lines, two suspects with the same atoms, two distances."""

from _a2_13 import A, B, CARBON, FULL, GREY, STRUT, figure, molecules, np, page, tint


@figure("a2-13-three-views-verdict", size=(FULL, 2.6), aspect="auto", kind="three-views",
        alt="Three views. (a) A carbon spectrum with eight lines. (b) Two suspects, two small cages with the same atoms and other "
            "bonds. (c) Two bars, A with 1.24 ppm and B with 2.73 ppm.")
def three_views_verdict(c):
    page(c, FULL, 2.6)
    for k, words in enumerate(("(a) what is measured", "(b) what we think of", "(c) what we write")):
        x = 0.05 + 4.52 * k
        c.rounded_rect(x, 0.75, x + 4.32, 6.5, 0.15, color=GREY, width=0.7, fill="white")
        c.text((x + 2.16, 0.38), STRUT + words)
    c.segment((0.4, 2.0), (4.05, 2.0), color="ink", width=0.7)
    for m, h in zip((17.2, 24.5, 31.0, 38.6, 45.1, 55.3, 63.0, 72.4), (0.7, 0.95, 0.9, 1.0, 0.75, 0.8, 0.5, 0.65), strict=True):
        x = 3.95 - 3.5 * (m - 12) / 65
        c.segment((x, 2.0), (x, 2.0 + 3.2 * h), color=CARBON, width=1.6)
    c.text((2.22, 1.5), STRUT + "shift in ppm")
    for name, y, ink, word in (("bicyclo-2-1-1-hexane", 5.0, A, "A"), ("bicyclo-2-2-0-hexane", 2.35, B, "B")):
        mol = molecules.structure(f"structures/{name}.yaml")
        xy = np.asarray(mol.xy, float)
        mid = (xy.min(axis=0) + xy.max(axis=0)) / 2
        molecules.skeletal(c, mol, at=tuple(np.array([7.1, y]) + 0.8 * (xy[0] - mid)), bond=0.8)
        put = np.array([7.1, y]) + 0.8 * (xy - mid)
        for k in (1, 2):                            # two methyl groups make eight carbon atoms
            out = put[k] - np.array([7.1, y])
            c.segment(put[k], put[k] + 0.55 * out / np.linalg.norm(out), color="ink", width=1.1)
        c.text((5.15, y), STRUT + r"\textbf{" + word + "}", color=ink)
    for x, v, ink, word in ((10.3, 1.2375, A, "A"), (12.15, 2.725, B, "B")):
        c.polygon([(x - 0.45, 2.0), (x + 0.45, 2.0), (x + 0.45, 2.0 + 1.2 * v), (x - 0.45, 2.0 + 1.2 * v)], color=ink, width=0.8, fill=tint(ink, 0.6))
        c.text((x, 2.3 + 1.2 * v), STRUT + f"{v:.2f}")
        c.text((x, 1.65), STRUT + r"\textbf{" + word + "}", color=ink)
    c.segment((9.4, 2.0), (13.0, 2.0), color="ink", width=0.8)
    c.text((11.25, 1.15), STRUT + "mean miss in ppm")
