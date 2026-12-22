"""F1, Chapter 6, fig:var-exact-test. The test for the volume and for the work, side by side."""

from _f1_06 import HOLD_P, HOLD_T, R

from chb.figlib import FULL, figure, table

T, P, H = 300.0, 1.2, 1e-4                                        # any state will do
VOLUME = (lambda t, p: R / p, lambda t, p: -R * t / p ** 2)       # the slopes with T and with p, for one mole
WORK = (lambda t, p: R, lambda t, p: -R * t / p)


def cross(pair):
    """The slope with p of the first and the slope with T of the second."""
    first, second = pair
    return (first(T, P + H) - first(T, P - H)) / (2 * H), (second(T + H, P) - second(T - H, P)) / (2 * H)


a, b = cross(VOLUME)
assert abs(a - b) < 1e-6 and abs(a + R / P ** 2) < 1e-6
a, b = cross(WORK)
assert abs(a) < 1e-9 and abs(b + R / P) < 1e-6


@figure("f1-06-exact-test", size=(FULL, 1.75), kind="drawing",
        alt="A table with two rows. For the change of the volume the number at dT is nR over p and the number at dp is minus nRT over p "
            "squared. The slope of the first with p is minus nR over p squared, and so is the slope of the second with T. For the work "
            "the numbers are nR and minus nRT over p, and the two slopes are 0 and minus nR over p, which are not equal.")
def exact_test(c):
    rows = ((r"$\mathrm{d}V$", "$nR/p$", "$-nRT/p^2$", "$-nR/p^2$", "$-nR/p^2$", "equal: exact"),
            (r"$p\,\mathrm{d}V$", "$nR$", "$-nRT/p$", "$0$", "$-nR/p$", "not equal"))
    t = table.Table(c, rows, head=("step", r"$a$, at $\mathrm{d}T$", r"$b$, at $\mathrm{d}p$", r"$(\partial a/\partial p)_T$",
                                   r"$(\partial b/\partial T)_p$", "the test says"), widths=(1.6, 2.1, 2.4, 2.3, 2.3, 2.5), height=0.78)
    t.tint(col=3, color=HOLD_T)
    t.tint(col=4, color=HOLD_P)
