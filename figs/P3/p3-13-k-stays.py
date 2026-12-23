"""P3, Chapter 13, fig:sqz-k-stays. One temperature, three pressures and one constant."""

from _p3_13 import ATM, HOT, LEAF, ROSE, grid, page, share, words

from chb.figlib import FULL, figure

COLOURS = "real"
ROWS = []
for atm in (10, 100, 300):
    y = share(HOT, atm * ATM)
    n, h = (1 - y) / 4, 3 * (1 - y) / 4
    q = y ** 2 / (n * h ** 3) / (atm * ATM) ** 2
    assert round(1e5 * q, 2) == 4.90
    ROWS.append((f"{atm} atm", f"{100 * n:.1f}", f"{100 * h:.1f}", f"{100 * y:.1f}", "$4.90\\times10^{-5}$"))


@figure("p3-13-k-stays", size=(FULL, 1.95), kind="graph",
        alt="A table for 450 degrees Celsius. At 10 atmospheres the gas has 2.2 percent of ammonia, at 100 it has 16.2 and at "
            "300 it has 32.0. The shares of nitrogen and hydrogen fall. The constant in the last column is 4.90 times ten to "
            "the minus five in each row.")
def k_stays(c):
    page(c, FULL, 1.95)
    head = ("pressure", "$\\mathrm{N_2}$, percent", "$\\mathrm{H_2}$, percent", "$\\mathrm{NH_3}$, percent", "$Q_\\mathrm{r}$ at balance")
    grid(c, 0.5, 4.5, (2.2, 2.4, 2.4, 2.5, 3.0), ROWS, head, row=0.8, colours={3: LEAF, 4: ROSE})
    words(c, (9.0, 0.75), "grows", color=LEAF, pos="below", gap=2)
    words(c, (11.5, 0.75), "does not", color=ROSE, pos="below", gap=2)
