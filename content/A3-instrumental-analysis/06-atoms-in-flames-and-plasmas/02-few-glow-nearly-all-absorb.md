---
title: Few glow, nearly all absorb
---

The flame is bright yellow. It looks as if every sodium atom in it were shining. How many are?

## Climbing a high step {#sec:flm-high-step}

An atom gives out its light when it falls from an upper level to a lower one. So it must be up there first. In a flame the push comes from collisions. The hot gas hits the atom, and now and then a hit is strong enough to lift it.

The yellow light of sodium has a wavelength of 589.3 nm, as a mean of its two lines. Its packets have an energy of 2.10 eV (@law:lin-photon). This is the height of the step. What does a flame of 2,500 K offer? The usual size of the energy that a collision has to give is $kT$, and here it is 0.215 eV. The step is ten times as high.

You know the rule for such steps (@law:bol-ratio). It counts single states. A level can have several states of the same energy, and each of them counts. We call their number $g$.

::: law law:flm-excited-share (The share of excited atoms) {lean="none: the rule for two states, multiplied by the numbers of states"}
In a gas at the temperature $T$, atoms have a lower level with $g_0$ states and an upper one with $g^*$ states, and the step between them is $\Delta E$. For $N_0$ atoms in the lower level there are in the upper one
$$ \frac{N^*}{N_0} = \frac{g^*}{g_0}\,\mathrm e^{-\Delta E/kT}. $$ {#eq:flm-excited-share}
:::

For sodium the lower level has 2 states. The yellow line is double because there are two upper levels close together, with 2 and 4 states [@kramida2024]. We take the two as one level with 6 states, so $g^*/g_0 = 3$.

::: example ex:flm-one-in-six-thousand (One in six thousand)
How many sodium atoms are excited at 2,500 K?

*The step in units of $kT$:* $\Delta E/kT = 2.104/0.2154 = 9.77$.

*The rule:* $N^*/N_0 = 3 \times \mathrm e^{-9.77} = 3 \times 5.73 \times 10^{-5} = 1.7 \times 10^{-4}$.

*Read it.* One atom in about six thousand is up. Of 10,000 atoms one or two shine, and the others are dark (@fig:flm-levels).
:::

::: figure fig:flm-levels {fig=a3-06-boltzmann-in-a-flame width=0.9}
Ten thousand sodium atoms at 2,500 K on their two levels. Each point below stands for 100 atoms. Above there are one or two atoms in all.
:::

So why is the flame so bright? Because the ones that shine do it again and again. An atom that has fallen is soon hit and lifted anew. And even one of six thousand is a great number when a cubic centimetre holds billions.

::: misconception mis:flm-glowing-crowd (A flame makes most atoms glow)
**The idea:** the whole flame is yellow, so all the sodium atoms in it are glowing.

**What is true:** at each moment one or two of ten thousand are excited (@ex:flm-one-in-six-thousand). For most other elements it is far fewer. Potassium has a lower step, and more of its atoms glow, but 998 of 1,000 are still dark. The rest are ready to absorb (@sec:flm-two-ways). We know of no study on this idea, so take it as an easy slip.
:::

::: figure fig:flm-crowd {fig=a3-06-misconception-glowing-crowd width=1}
The wrong picture and a better one. The right field has 10,000 small squares, and two of them are bright.
:::

## Zinc does not glow {#sec:flm-zinc}

Now put zinc in the place of sodium. Its strongest line for a measurement lies at 213.856 nm, far in the ultraviolet. A shorter wave means a higher step: 5.80 eV.

::: example ex:flm-zinc-does-not-glow (Zinc in the same flame)
The lower level of zinc has 1 state and the upper one has 3 [@kramida2024]. So the ratio of states is 3 again.

*The step:* $5.80/0.2154 = 26.9$.

*The rule:* $3 \times \mathrm e^{-26.9} = 6 \times 10^{-12}$.

*Read it.* One atom in 160 thousand million is excited. In a cubic centimetre of the flame there are about 23 thousand million zinc atoms, if the water had 1 mg of zinc in a litre. So most of the time not one atom in this space is up.
:::

The step went up by a factor of 2.8, and the share fell by a factor of 28 million. This is how an exponential works. A small change in the exponent is a large change in the result.

::: figure fig:flm-share {fig=a3-06-share-against-temperature width=1 interactive=heat-the-flame}
The share of excited atoms for three elements, from @eq:flm-excited-share. Each step of the scale is a factor of 100. You can choose the temperature and the element.
:::

| Temperature | 2,000 K | 2,250 K | 2,500 K | 7,000 K |
| --- | --- | --- | --- | --- |
| sodium, 589.3 nm | $1.5 \times 10^{-5}$ | $5.8 \times 10^{-5}$ | $1.7 \times 10^{-4}$ | 0.092 |
| calcium, 422.673 nm | $1.2 \times 10^{-7}$ | $8.1 \times 10^{-7}$ | $3.7 \times 10^{-6}$ | 0.023 |
| zinc, 213.856 nm | $7 \times 10^{-15}$ | $3 \times 10^{-13}$ | $6 \times 10^{-12}$ | $2 \times 10^{-4}$ |

The last column belongs to a plasma. There zinc shines as sodium does in a flame.

## Two ways to ask {#sec:flm-two-ways}

An atom can answer in two ways. You can wait for the few that glow. Or you can send light through the gas and see what the many take out of it.

::: definition def:flm-atomic-absorption (Two ways to read free atoms) {lean="none: a definition, with nothing to prove"}
**Atomic emission** is the light of a line that excited free atoms give out. The more atoms there are, the brighter it is. In **atomic absorption spectrometry** a lamp sends light of a line through free atoms, and the instrument measures the absorbance of this line. The more atoms there are, the less light is left.
:::

For absorption you know the law already. The atoms are the dye, the flame is the cell, and the absorbance grows with their number (@law:bee-beer-lambert). There is one difference: nobody knows how many atoms stand in the light. So the slope is not computed. It comes from standards that go through the same flame.

## Ten degrees more {#sec:flm-ten-degrees}

A flame flickers. A little more gas, a draught from the door, and its temperature moves by some degrees. What does this do to the two ways?

::: example ex:flm-ten-degrees (Ten degrees more)
Take sodium at 2,500 K and at 2,510 K.

*The glow* grows with $N^*$. The exponent goes from 9.766 to 9.727, so
$$ \frac{N^*(\qty{2510}{K})}{N^*(\qty{2500}{K})} = \mathrm e^{\qty{9.766}{}-\qty{9.727}{}} = \mathrm e^{\qty{0.039}{}} = \qty{1.040}{} . $$
There are 4 percent more bright atoms.

*The absorption* comes from $N_0$. Of a million atoms 172 were up before and 179 are up now. So 7 have left the lower level, and this is 0.0007 percent of it.

*Read it.* The glow changes nearly six thousand times as much as the number of atoms that can absorb.
:::

::: figure fig:flm-ten-more {fig=a3-06-ten-degrees-more width=0.9}
What 10 K more do to sodium at 2,500 K: to the bright atoms and to the dark ones. The right bar is drawn as a line, because no bar could be so low.
:::

This is the answer to the prediction. Does it mean that absorption does not care about the temperature? No. A hotter flame breaks more pairs, it is thinner, and it makes more ions. All this changes the number of free atoms, and both ways feel it. But the exponential hits the glow only.

*So which way is better?* Ask the step. A low step in the visible, as for sodium, gives enough glow in a flame, and no lamp is needed. A high step, as for zinc, leaves the flame dark. There absorption is the way, or a much hotter place.

::: figure fig:flm-check-glow {fig=a3-06-check-glow-or-absorb width=0.95}
For the check: three elements, their steps, and the two ways in a flame of 2,500 K. The table is not filled in.
:::

::: check chk:flm-share
1. Fill in the table of @fig:flm-check-glow. For which element would you use the glow?
2. In @ex:flm-one-in-six-thousand, what changes if both levels had the same number of states?
3. Zinc again: do 10 K more change its glow by more or by less than 4 percent? Say it without a calculation.
4. The absorbance needs a reading without the sample. What is it here?
:::
