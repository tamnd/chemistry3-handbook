"""M3, Chapter 6, fig:jnc-check-mix. The bent line of the model and the energy of a photon of 520 nm. The figure does not tell the share."""

from _m3_06 import BEND, ELECTRON, FULL, HOLE, ev, figure, mix, note, np, page, pl, say

assert round(ev(520), 2) == 2.38 and round(mix(0.276), 2) == 2.38


@figure("m3-06-check-mix-a-colour", size=(FULL, 3.0), kind="graph",
        alt="The gap of the model against the share of indium from 0 to 0.5. The line falls from 3.42 to 1.70 electronvolts and bends a little. A level dashed line stands at 2.38 electronvolts, "
            "the energy of a photon of 520 nanometres.")
def read(c):
    page(c, FULL, 3.0)
    f = pl.Frame(c, (0, 0.5), (1.5, 3.5), box=(1.5, 1.5, 12.4, 6.6))
    ticks = [0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5]
    f.axes(x="", y="", xticks=ticks, xticklabels=[f"{t:g}" if i % 2 == 0 else "" for i, t in enumerate(ticks)], yticks=[1.5, 2.0, 2.5, 3.0, 3.5], yticklabels=["1.5", "2.0", "2.5", "3.0", "3.5"])
    c.path([f(x, mix(x)) for x in np.linspace(0, 0.5, 80)], color=ELECTRON, width=2.0)
    c.segment(f(0, ev(520)), f(0.5, ev(520)), color=HOLE, width=1.2, dash="dashed")
    say(c, f(0.49, 0)[0], f(0, ev(520))[1] + 0.3, "photon of 520 nm", pos="left")
    say(c, 6.9, 0.45, "share of indium, x")
    say(c, 0.3, 7.2, "gap / eV", pos="right")
    note(c, 12.7, 7.2, f"model, bend {BEND} eV")
