"""F2, Chapter 10, fig:mel-solved. At 125 °C: urea from a jar, the same urea with bottle 1, and with bottle 2."""

from _f2_04 import PUSH
from _f2_10 import CINNAMIC, GOOD, UREA, melted, tube

from chb.figlib import FULL, figure

assert melted(UREA, CINNAMIC, 0.29, 125) == 1.0
SHOWN = ((0, "dry", ("urea", "from the jar"), None, ""), (6.6, "dry", ("bottle 1", "with urea"), GOOD, "no fall: urea"),
         (13.2, "clear", ("bottle 2", "with urea"), PUSH, "a fall: not urea"))


@figure("f2-10-bottles-solved", size=(FULL, 2.4), kind="drawing",
        alt="Three thin tubes at 125 degrees Celsius. The first holds urea from a jar with a good label, a dry powder. The second holds the solid of bottle 1 ground with this urea; it "
            "is dry too. The third holds the solid of bottle 2 ground with the urea; it is a clear liquid.")
def solved(c):
    c.view(-1.4, 18.6, -0.7, 5.7)
    for i, (x, what, name, colour, says) in enumerate(SHOWN):
        tube(c, x, 0, what, seed=21 + 4 * i, long=5.0)
        for k, line in enumerate(name):
            c.text((x + 1.1, 3.6 - 0.75 * k), line, pos="right", gap=0, size="small")
        if says:
            c.text((x + 1.1, 1.6), says, pos="right", gap=0, size="small", color=colour)
