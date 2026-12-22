"""F2, Chapter 10, fig:mel-range. Benzoic acid with 0, 2 and 10 % of strangers at four temperatures. The numbers come from the simplest law."""

from _f2_10 import BENZOIC, CINNAMIC, melted, stage, tube

from chb.figlib import FULL, figure

AT = (80, 110, 118, 122)
SHARES = (0.0, 0.02, 0.10)
SHOWN = [[stage(melted(BENZOIC, CINNAMIC, x, t)) for x in SHARES] for t in AT]
assert SHOWN == [["dry"] * 3, ["dry", "dry", "sinking"], ["dry", "wet", "clear"], ["dry", "clear", "clear"]], SHOWN


@figure("f2-10-melting-range", size=(FULL, 2.2), panels=4, kind="drawing",
        alt="Three thin tubes at four temperatures. They hold benzoic acid with no strangers, with 2 percent and with 10 percent. At 80 degrees Celsius all are dry. At 110 "
            "degrees the third one sinks into its liquid. At 118 degrees the third is clear and the second is wet. At 122 degrees the second is clear too, and the first is still "
            "dry.")
def melting_range(*cs):
    for c, t, row in zip(cs, AT, SHOWN, strict=True):
        c.view(-3.1, 3.1, -1.5, 4.9)
        for x, share, what, seed in zip((-2, 0, 2), SHARES, row, (4, 9, 13), strict=True):
            tube(c, x, 0, what, seed=seed, long=4.5)
            c.text((x, -0.95), rf"{100 * share:.0f} \%", gap=0, size="small")
        c.caption = f"{t} °C"
