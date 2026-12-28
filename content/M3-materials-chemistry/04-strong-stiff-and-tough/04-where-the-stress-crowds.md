---
title: Where the stress crowds
---

So far every square millimetre of a bar did the same work. This is true for a smooth bar and for hardly any real thing. Real things have holes for screws, corners, steps and scratches. What does the pull do there?

## Lines of force {#sec:tou-lines-of-force}

Drill a round hole into a wide plate and pull. The hole takes away one tenth of the width, say. So the rest has to bear a little more, about a tenth. *Is this the whole story?*

It is not, because the rest does not share fairly. Think of a stream with a big stone in it. The water that would have gone through the stone has to go round it, and right beside the stone it runs fastest. In a plate the force does something like it. Draw lines so that between two neighbours the same force is carried. These are *lines of force*. Where they crowd, the stress is high.

::: figure fig:tou-lines-of-force {fig=m3-04-lines-of-force-round-a-hole width=1 interactive=tou-lines-of-force}
Lines of force in three wide plates. The slit takes away much less material than the round hole, and at its ends the lines crowd much more. On screen you can press the hole flat.
:::

The lines cannot cross the empty hole. All of them that would have gone through it squeeze past at its two sides. Far away they do not even notice that there is a hole.

## Three, whatever the size {#sec:tou-three-at-a-hole}

How much more is it at the edge? For a round hole in a wide plate E. Kirsch computed the answer long ago [@wikipediastressconcentration2026]. At the distance $x$ from the middle of a hole with the radius $R$, on the line across the pull, the stress is
$$ \sigma(x) = \sigma\Bigl(1 + \frac{1}{2}\frac{R^2}{x^2} + \frac{3}{2}\frac{R^4}{x^4}\Bigr) . $$ {#eq:tou-kirsch}

We do not derive it, but we can test it. At the edge $x = R$, and the bracket is $1 + \tfrac12 + \tfrac32 = 3$. *Three times the stress*, and the size of the hole has dropped out. A pinhole and a porthole both make three.

::: figure fig:tou-three-at-a-hole {fig=m3-04-three-at-a-hole width=1}
The stress beside a round hole, from @eq:tou-kirsch. It is high at the edge, and three radii from the middle it is nearly normal.
:::

::: derivation der:tou-missing-force (Does the account balance?)
The hole carries nothing. So the plate on each side has to carry extra, and the extra must be just what the half of the hole would have carried. For each millimetre of thickness this is $\sigma R$.

*Add up the extra stress* from the edge to far away:
$$ \int_R^\infty\!\Bigl(\frac{1}{2}\frac{R^2}{x^2} + \frac{3}{2}\frac{R^4}{x^4}\Bigr)\sigma\,\mathrm{d}x = \sigma\Bigl(\frac{1}{2}\frac{R^2}{R} + \frac{3}{2}\frac{R^4}{3R^3}\Bigr) = \sigma\Bigl(\frac{R}{2} + \frac{R}{2}\Bigr) = \sigma R . $$

It balances, to the last newton. Nothing is lost at a hole. It is only paid by the nearest neighbours.
:::

## Now make it sharp {#sec:tou-make-it-sharp}

Press the round hole flat, until it is a slit across the pull. The lines have to turn round a sharp end, and in @fig:tou-lines-of-force they crowd there even more. The rule is named after Inglis [@wikipediastressconcentration2026]. It needs two lengths: the half length $a$ of the slit, and the radius $r$ at its end.

::: definition def:tou-stress-concentration (Stress concentration) {lean="none: a definition, with a stated result of elasticity"}
The **concentration of stress** at a hole is the largest stress at its edge, divided by the stress far away. For a slit across the pull, with the half length $a$ and the radius $r$ at its end,
$$ \frac{\sigma_\text{edge}}{\sigma} = 1 + 2\sqrt{\frac{a}{r}} . $$ {#eq:tou-inglis}
:::

Test it with the round hole. There $a = r$, and we get $1 + 2 = 3$ again. Good.

::: example ex:tou-hole (A slit in a plate)
*The question.* A wide plate is pulled with 20 MPa. It has a round hole of 20 mm. Another plate has a slit of 20 mm, whose ends have a radius of 0.05 mm. How large is the stress at the edge of each?

*The round hole.* The factor is 3, so 60 MPa.

*The slit.* Here $a = \qty{10}{mm}$ and $a/r = 10/0.05 = 200$. The root is 14.1, and the factor is $1 + 2\times14.1 = 29$. The stress is $29\times20 = \qty{590}{MPa}$, rounded to ten.

*Look back.* Both holes are just as wide. In the second plate less material is missing, and it is in much greater danger: 590 MPa is more than any bar of the class could bear. *It is not the missing material that counts. It is the sharp end.*
:::

::: figure fig:tou-sharp-end {fig=m3-04-sharp-end-high-stress width=1}
The factor at the end of a slit of 20 mm, from @eq:tou-inglis. When the end is a hundred times sharper, the stress is ten times higher.
:::

## What designers do with it {#sec:tou-round-corners}

Look around for inner corners. The windows of a ship and of an aeroplane have round corners. So has the place where the head of a screw meets its shaft, and the step in an axle. Nobody does this for beauty. A round corner lets the lines turn slowly.

::: figure fig:tou-round-corner {fig=m3-04-round-corner-of-a-window width=1}
The same window with square corners and with round ones. The lines are drawn by hand.
:::

It also works the other way. A small notch at the edge of a bag of crisps tells the tear where to begin, and then you need little force. The notch is a sharp end that somebody *wanted*.

## Something does not fit {#sec:tou-riddle}

Go on with the rule. A real crack in glass is as sharp as glass can be: at its end there is one bond, and the next one is broken. So take the distance of two atoms for the radius, 0.25 nm. For a crack of 20 mm the factor is
$$ 1 + 2\sqrt{\frac{\qty{10}{mm}}{\qty{0.25}{nm}}} = 12{,}650 . $$

A window with a long crack often stays in its frame for weeks. Its own weight and the wind pull with a stress of, say, 1 MPa. At the end of the crack this makes 12,650 MPa. No glass bears that much. The window should have fallen on the first day.

It did not. So the largest stress cannot be the right question. It says that every crack must run, and most of them stay. We need another question, and it was Griffith who found it.

::: figure fig:tou-check-where-it-tears {fig=m3-04-check-where-it-tears width=1}
For check question 1. In each plate one of the two places tears first. The plates are much wider than drawn.
:::

::: check chk:tou-where-the-stress-crowds
1. In each plate of @fig:tou-check-where-it-tears, does it begin to tear at 1 or at 2? Give your reason in one sentence each.
2. A round hole of 5 mm is drilled larger, to 10 mm, in a plate of one metre width. What happens to the largest stress? And in a narrow strip?
3. A slit is 8 mm long and has ends with a radius of 0.5 mm. What is its factor? By how much does it go down when the ends are drilled out to a radius of 2 mm and the length grows to 11 mm?
:::
