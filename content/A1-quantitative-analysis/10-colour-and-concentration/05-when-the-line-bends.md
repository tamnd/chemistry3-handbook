---
title: When the Line Bends
---

The law says that the absorbance against the concentration is a straight line. You measure it, and at the upper end your points fall away to the right. Nobody made a mistake. Three different things can do this, and each of them needs another cure. Which one is it?

## Light that never met the dye {#sec:bee-stray}

A little light reaches the detector without having gone the right way. It has bounced off a wall of the instrument, or it has the wrong colour, because no grating is perfect. For the light that it is, the dye does nothing.

::: definition def:bee-stray-light (Stray light) {lean="none: a name for a part of the light in an instrument"}
**Stray light** is light that reaches the detector and does not belong to the chosen band of colours, or has not gone through the sample. Its share $s$ is the part of the reading at 100 percent that comes from it.
:::

::: figure fig:bee-stray {fig=a1-10-stray-light-path width=1}
Most of the light goes through the sample. A little goes round it. When the sample is clear, nobody notices. When it is dark, the detector sees nothing else.
:::

If the share $s$ always arrives, the instrument reads

$$ T_\text{read} = (1 - s)\, T + s , $$ {#eq:bee-stray}

and it makes an absorbance of it as if nothing had happened.

::: example ex:bee-stray (One percent of stray light)
An instrument has $s = 0.01$. What does it read for a true absorbance of 1, 2 and 3?

For $A = 1$ the light is $0.99 \cdot 0.100 + 0.01 = 0.109$, and the instrument says 0.963. For $A = 2$ it is $0.99 \cdot 0.0100 + 0.01 = 0.0199$, and it says 1.701. For $A = 3$ it says 1.959.

Go on to an infinite amount of dye. No true light is left, so $T_\text{read} = 0.01$ and $A = 2$. The instrument *cannot* say more than 2.
:::

So stray light builds a ceiling, at $-\log_{10} s$ (@fig:bee-ceiling). This is also how you find it. Put something quite black into the light, and see what the instrument says. If it says 2.6, then $s$ is $10^{-2.6}$, a quarter of a percent.

::: figure fig:bee-ceiling {fig=a1-10-ceiling-of-absorbance width=1}
What an instrument reads against the true absorbance, for three shares of stray light. Each line leaves the straight one early and ends at a ceiling. Computed from @eq:bee-stray.
:::

The danger is not the ceiling itself, which everybody sees. It is the part before it. With one percent of stray light a true 1.0 reads 4 percent too low, and nothing looks wrong.

## A band that is too broad {#sec:bee-broad}

The second reason you know from @sec:bee-slit. If the light has several colours and the dye takes them unequally, the colours that come through easily are heard louder, the more the darker the liquid is. The line bends down, softly, and it has no flat ceiling at the darkness where you work. On a flank it is bad and at a top it is small.

## A dye that is two dyes {#sec:bee-bends}

The third reason sits in the bottle and not in the instrument. Many dyes are acids or bases, and the two forms have two colours. How much there is of each form depends on the concentration, as for every weak acid (@eq:pro-short of Volume P2 comes from it). So "the dye" is not one substance, and thinning it does more than thin it.

::: figure fig:bee-two-forms {fig=a1-10-dye-in-two-forms width=1}
An invented dye that is a weak acid. Left: the spectra of its two forms. Right: the share of the form HA when you thin it. In a strong solution most of the dye is HA, in a thin one most has given its proton away. At the crossing point of the two spectra the sum does not notice.
:::

::: example ex:bee-thin-a-dye (Thinned ten times)
A dye HA has $K_\mathrm{a} = 1.0 \times 10^{-5}$. (The dye is invented.) We measure at a colour that only HA takes. What happens when a solution with $1.0 \times 10^{-4}$ mol/L of the dye is thinned ten times with pure water?

*Before.* From $x^2/(c - x) = K_\mathrm{a}$ with $c = 1.0 \times 10^{-4}$ we get $x = 2.70 \times 10^{-5}$. So 73 percent are HA, $7.30 \times 10^{-5}$ mol/L.

*After.* With $c = 1.0 \times 10^{-5}$ we get $x = 6.18 \times 10^{-6}$. Now 38 percent are HA, $3.82 \times 10^{-6}$ mol/L.

The absorbance falls by the factor $73.0/3.82 = 19$ and not by 10. Somebody who measures the thinned sample and multiplies by ten reports half of the dye.
:::

The law itself is not broken here. For each *form* it holds as it did before. What fails is our sentence "the concentration of the dye", because the light does not know about our label on the bottle. And there are two cures. You can hold the acidity with a buffer, so that the share of HA stays the same at each dilution. Or you can measure at a colour where both forms take the same light. There the curves of the two spectra cross, and it is called an *isosbestic point*. At this place the sum of the two does not change when one becomes the other.

@sec:bee-five-strengths has a real pair, the two ions of chromium(VI), and there you find the chemistry in the third digit of an old table.

Two more things can bend a line when a solution is really strong, above about 0.01 mol/L. The molecules are then so close that they change each other's colour. And the solution bends light in another way than the solvent does. Harvey calls this the fundamental limit of the law [@harveyac21]. In thin solutions you may forget it.

## Which of the three is it? {#sec:bee-which-bend}

@fig:bee-three-bends has the three lines side by side. They look much alike in their first half. You could fit a curve through the points and go on, and many people do. Then you have a curve that holds for today, with this slit and this water. It is better to ask.

::: figure fig:bee-three-bends {fig=a1-10-three-bends width=1}
Three lines that bend. Left: 1 percent of stray light, with a ceiling. Middle: a band of 20 nm on the flank of methylene blue. Right: the dye of @ex:bee-thin-a-dye, whose line bends *up*. The thin line is the law. Computed.
:::

You need an experiment that treats the three differently, and you have it already. It is the two glasses of tea. Double the *concentration*, and measure. Then take the first solution again, and double the *way* through it, with a cell of 2 cm.

In both cases $c \cdot l$ is doubled. Stray light and a broad band live in the instrument. They know only how much light comes out of the cell, so they make the *same* error both times, and the two readings are equal. The chemistry lives in the solution. A longer cell does not thin anything, so the shares of the forms stay as they were, and the two readings are *different*. If they are different, look at your dye. If they are equal, look at your instrument.

One more turn separates the two faults of the instrument. Make the slit narrower, or go from the flank to the top. If the line gets straighter, it was the band. If it does not move, look for stray light, with something black.

::: figure fig:bee-which-test {fig=a1-10-which-bend-test width=1}
Two questions to a bent line. The first one asks whether the depth and the concentration do the same. The second one asks the slit.
:::

| What you see | Twice the depth against twice the concentration | A narrower slit | The cure |
| --- | --- | --- | --- |
| stray light: a flat ceiling | the same reading | does not help | a darker instrument, a paler sample |
| a broad band: a soft bend | the same reading | helps | a narrow slit, the top of the band |
| two forms: a bend up or down | another reading | does not help | a buffer, or the crossing point |

And if you have no time for all this? Then thin the sample, so that you are in the straight part. That is the most used cure in the world. But now you know for which of the three it is a trap: for the dye with two forms, thinning is the cause and not the cure.

::: check chk:bee-which-bend
@fig:bee-check-bend has three bent lines from three laboratories. Each laboratory did one more experiment.

1. In laboratory 1 the reading stops at 1.30 whatever they pour in. What is the share of stray light?
2. In laboratory 2 a cell of 2 cm with a solution of 10 mg/L reads 0.71, and a cell of 1 cm with 20 mg/L reads 0.71. Which cause is out?
3. In laboratory 3 the first reads 0.71 and the second 0.83. What would you add to the solutions?
:::

::: figure fig:bee-check-bend {fig=a1-10-check-which-bend width=1}
For the check. The dots are readings, and the thin line is the law. The numbers are invented.
:::
