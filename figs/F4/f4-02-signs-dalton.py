"""F4, Chapter 2, fig:sym-dalton-metals. The metals on Dalton's plate of 1808: photos/dalton-plate-4-metals."""

from chb.figlib import FULL, figure, photo


@figure("f4-02-signs-dalton", size=(FULL, 1.95), kind="photograph",
        alt="A cut from a yellowed page with twelve circles, numbered 9 to 20. The circles 13 to 19 have letters in them: I, Z, C, "
            "L, S, P and G. The others have strokes or dots. Labels of ours say iron at the I, copper at the C and silver at the S.")
def signs_dalton(c):
    p = photo.show(c, photo.read("photos/dalton-plate-4-metals"), width=11.6)
    p.label((676, 104), "iron", to=(0.55, -0.6))
    p.label((985, 80), "copper", to=(0.0, -0.95))
    p.label((335, 250), "silver", to=(-0.8, 0))
