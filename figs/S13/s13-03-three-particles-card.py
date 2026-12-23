"""S13, Chapter 3, fig:zed-three-particles. The three particles of the atom with their mass and their charge (refs/codata2022.yaml)."""

from _s13 import ELECTRON, NEUTRON, PROTON, page
from _s13_03 import ball

from chb.figlib import FULL, figure


@figure("s13-03-three-particles-card", size=(FULL, 1.55), kind="particles",
        alt=("Three cards. Proton: mass 1.0073 u, charge plus 1, in the nucleus. Neutron: mass 1.0087 u, charge 0, in the nucleus. "
             "Electron: mass 0.00055 u, charge minus 1, around the nucleus."))
def three(c):
    page(c, FULL, 1.55)
    for k, (kind, name, mass, charge, place, colour) in enumerate((
            ("p", "proton, p", "1.0073 u", "+1", "in the nucleus", PROTON), ("n", "neutron, n", "1.0087 u", "0", "in the nucleus", NEUTRON),
            ("e", "electron, e", "0.00055 u", "−1", "around the nucleus", ELECTRON))):
        x = 0.25 + 4.37 * k
        c.rounded_rect(x, 0.2, x + 4.2, 3.75, 0.12, color=colour, width=0.9)
        ball(c, kind, x + 0.65, 3.1, 0.32 if kind != "e" else 0.26)
        c.label((x + 1.25, 3.1), name if kind != "e" else r"electron, $\mathrm{e^-}$", pos="right", gap=0, math=False)
        for y, left, right in ((2.15, "mass", mass), (1.4, "charge", charge), (0.65, "", place)):
            c.text((x + 0.3, y), left, pos="right", gap=0, size="footnotesize", color="mutedtext") if left else None
            c.text((x + (1.75 if left else 0.3), y), right, pos="right", gap=0)
