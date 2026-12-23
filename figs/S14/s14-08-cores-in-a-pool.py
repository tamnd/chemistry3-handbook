"""S14, Chapter 8, fig:met-cores-in-a-pool. One layer of copper: 18 cores and 18 electrons."""

from _s14_08 import STRUT, core, electron, packed, page, pool

from chb.figlib import FULL, figure


@figure("s14-08-cores-in-a-pool", size=(FULL, 2.55), kind="particles",
        alt="Three packed rows with six red cores each, and each core has one plus. Between them 18 small blue electrons with a minus stand at random places on a pale green ground. "
            "Under the layer a key names the core and the electron.")
def cores_in_a_pool(c):
    page(c, FULL, 2.55)
    pool(c, (0.25, 1.05, 13.2, 6.3), packed(1.25, 1.95, 3, 6, 2.0), 18, r=0.42, re=0.15, seed=17, gap=0.45)
    core(c, (2.0, 0.45), r=0.27)
    c.text((2.35, 0.45), STRUT + "core of a copper atom, 1+", pos="right", gap=0)
    electron(c, 8.1, 0.45, 0.12)
    c.text((8.35, 0.45), STRUT + "electron of the pool", pos="right", gap=0)
