---
title: One Out or One In
---

A bench has six seats, and all are taken. A seventh person comes. Either somebody gets up first, and then there is an empty seat. Or the seventh squeezes in, and for a moment seven sit where six belong. How would you find out which it was, if you could not look?

## Five for a moment {#sec:exg-five}

::: figure fig:exg-one-out {fig=i2-12-one-out-first width=1 interactive=six-five-six}
One out first. The old ligand goes, five are left, and then a new one takes the empty place. The curve is the energy on the way, with a shallow valley for the five. A drawing, no measurement.
:::

In the first way the bond to the old ligand breaks completely before the new one is there. For a moment the metal has five neighbours. This moment is a small valley between two passes, and the first pass is the higher one: breaking costs, taking is cheap.

$$\ce{ML6 -> ML5 + L} \qquad \text{slow}$$

$$\ce{ML5 + Y -> ML5Y} \qquad \text{fast}$$

The slow step decides (@def:fas-rate-determining-step). In the slow step the newcomer Y does not appear. So the rate hangs on the complex and on nothing else:

$$\text{rate} = k\,[\ce{ML6}]$$

Twice as much Y in the glass changes nothing. A better Y changes nothing.

## Seven for a moment {#sec:exg-seven}

::: figure fig:exg-one-in {fig=i2-12-one-in-first width=1}
One in first. The newcomer sits down beside the six, and then one of the old ones goes. Here the valley in the middle has seven neighbours. A drawing, no measurement.
:::

In the second way the new bond is made before the old one breaks.

$$\ce{ML6 + Y -> ML6Y} \qquad \text{slow}$$

$$\ce{ML6Y -> ML5Y + L} \qquad \text{fast}$$

Now Y stands in the slow step, and so it stands in the rate:

$$\text{rate} = k_2\,[\ce{ML6}][\ce{Y}]$$

Twice as much Y, twice as fast. And a Y that likes to bind to this metal is faster than one that does not.

::: figure fig:exg-newcomer {fig=i2-12-does-the-newcomer-count width=1}
The rate against the concentration of the newcomer, for one complex and two newcomers Y and Z. Left one out first: both give the same flat line. Right one in first: two lines through zero, each with its own slope. Computed from the two laws with made-up constants.
:::

So there is an experiment. Change the amount of the newcomer, and then change the newcomer. If the rate does not care, one goes out first. If it does, one comes in first, or at least helps.

The square ions of @sec:exg-mark have passed this test. For $\ce{[Ni(CN)4]^2-}$, $\ce{[Pd(CN)4]^2-}$ and $\ce{[Pt(CN)4]^2-}$ the rate grows in step with the complex *and* with the free ligand [@monlien2002]. One in first. With four neighbours in a square there is space for a fifth.

::: check chk:exg-which-way
@fig:exg-check-way shows the rate of three exchanges P, Q and R against the concentration of the newcomer. The complex has the same concentration everywhere.

1. Which of them goes one out first?
2. Which goes one in first?
3. The third one starts above zero and climbs. Give a simple explanation with both ways at once.
:::

::: figure fig:exg-check-way {fig=i2-12-check-which-way width=1}
For @chk:exg-which-way. The lines are made up.
:::

## When the newcomer is the glass itself {#sec:exg-solvent}

The clock of @sec:exg-clock was measured with water that changes for water. Can one ask there whether the newcomer counts? No. The newcomer is the solvent. Its concentration is 55 mol/L, and one cannot double it. Both laws then look the same.

Then what? One can *press*. If the way leads over seven neighbours, the newcomer is pulled in from the glass, and at the top of the pass everything together takes up *less* room. Pressure helps a change that needs less room. If the way leads over five, the one that leaves needs *more* room, and pressure holds it up. The change of the volume up to the pass is $\Delta V^\ddagger$, and

$$\ln\frac{k_p}{k_0} = -\frac{p\,\Delta V^\ddagger}{RT}$$

if $\Delta V^\ddagger$ does not itself change with the pressure.

::: example ex:exg-pressure (One thousand times the air)
*The question.* For the square ion of platinum $\Delta V^\ddagger = -27\ \mathrm{cm^3/mol}$ [@monlien2002]. How much faster is the exchange under 100 MPa, a thousand times the pressure of the air?

*The exponent.* $100 \times 10^6\ \mathrm{Pa} \times 27 \times 10^{-6}\ \mathrm{m^3/mol} = 2700$ J/mol. Divided by $RT = 2479$ J/mol this is 1.09.

*The answer.* $\mathrm{e}^{1.09} = 3.0$. Three times as fast. With +27 it would be three times as slow.

*And the others?* Palladium has −22 and nickel −19: factors of 2.4 and 2.2. All three shrink on the way. This fits what the concentrations have said.
:::

With such measurements Merbach's group went along the row. The two ways turn out to be the ends of a scale. Mostly one goes and one comes at nearly the same time, and one of the two is a little ahead. In water at manganese(II) the newcomer is ahead, and at iron(II), its neighbour in the row, the one that leaves [@helmmerbach2019]. You will meet the whole scale and its names in I7.

And notice one thing. Manganese and iron are both fast, 48 ns and 230 ns, and they go different ways. *How long* and *which way* are again two different questions.

## Back to the hands {#sec:exg-back-to-hands}

Two questions of earlier chapters are still open.

*The en on nickel* (@sec:che-where). One hand of the en lets go, hangs on its cord, and mostly holds again. This is one out first, inside one molecule. For the whole en to leave, a newcomer has to take the empty place *before* the hand comes back. So one can guess that an en stays longer than an ammonia. We did not find a measured time for it, and so the line in the passport stays empty. You know now what you would have to look for: a mark on the free en.

*The propeller* (@def:cis-propeller). $\ce{[Co(en)3]^3+}$ has a left and a right form, and in the course of time one can go over into the other. It may do so without letting go of anything, by turning through a prism. Or one hand lets go, the five that are left shift, and the hand holds again at another place. Both end at the same form. How to tell them apart? Think of a glass with marked en in it. If the propeller turns over and *no* mark has got in, then no en has left completely. This strikes out one way, and leaves two. To separate those one needs another idea. An experiment seldom says "so it is". It says "so it is not".

::: pitfall
A drawing of a way is not a film. Nobody has watched the five in @fig:exg-one-out. We have a rate, how it hangs on the concentrations and on the pressure, and a drawing that fits them. Several drawings may fit.
:::

**Look back.** One out first, one in first. Ask the newcomer whether it counts, and if the newcomer is the water itself, press.
