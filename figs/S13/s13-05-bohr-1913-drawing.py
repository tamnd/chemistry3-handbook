"""S13, Chapter 5, fig:fla-bohr-1913-drawing. Bohr's rings of 1913 beside the steps of hydrogen: the same drop drawn twice.
The rings are dashed, because no measurement shows a track. Their radii are to scale, 1 to 4 to 9."""

from _s13 import electron, page, proton
from _s13_05 import HYDROGEN, INK, ripple, step

from chb.figlib import FULL, figure


@figure("s13-05-bohr-1913-drawing", size=(FULL, 3.0), kind="drawing",
        alt="Left, the picture of 1913: a proton with three dashed rings, and an electron that jumps from the third ring to the second while a red packet leaves. The words below say: tracks, no. "
            "Right, the steps 1, 2 and 3 of hydrogen, with a red arrow from step 3 to step 2 and the same packet. The words below say: steps, yes.")
def bohr(c):
    page(c, FULL, 3.0)
    x0, y0, r = 3.6, 4.35, 0.305
    for n in (1, 2, 3):
        c.circle((x0, y0), r * n * n, color="muted", width=1.0, dash="dashed")
        c.text((x0, y0 - r * n * n - (0.17 if n > 1 else 0.17)), str(n), gap=0, size="footnotesize", color="muted")
    proton(c, x0, y0)
    electron(c, x0 + 4 * r, y0)
    c.circle((x0 + 9 * r, y0), 0.1, color="muted", fill="white", width=0.7)
    c.arrow((x0 + 9 * r - 0.12, y0), (x0 + 4 * r + 0.2, y0), color=INK["red"], width=1.8)
    ripple(c, (x0 + 2.0, y0 + 0.28), (x0 + 3.9, y0 + 1.75), INK["red"], waves=5)
    c.text((x0, 0.95), "Bohr's picture of 1913", gap=0, size="small")
    c.text((x0, 0.42), r"tracks: \textbf{no}", gap=0)
    k = 0.36
    y = lambda e: 1.75 + k * (e + 13.6)
    for n in (1, 2, 3):
        step(c, 8.9, 11.6, y(HYDROGEN[n - 1]), f"step {n}")
    c.arrow((9.9, y(-1.51)), (9.9, y(-3.4) + 0.04), color=INK["red"], width=2.0)
    ripple(c, (10.2, y(-2.45)), (12.4, y(-2.45)), INK["red"], waves=5)
    c.text((10.25, 0.95), "the steps that were measured", gap=0, size="small")
    c.text((10.25, 0.42), r"steps: \textbf{yes}", gap=0)
