---
title: Two lines of minus
---

The outside of a helix has nothing to do with the letters. It is a pair of lines, and each has a negative charge at each step. Like charges push each other away. So the helix lives with a force inside it that would tear it apart, and it lives with this force all the time. What keeps the peace is the water around it, or rather what is dissolved in the water.

## Six charges on a nanometre {#sec:dhm-six-charges}

::: figure fig:dhm-minus-lines {fig=b3-02-minus-every-few-angstroms width=1}
A piece of the helix, drawn as two lines of phosphates, in little salt and in much salt. Around it there are more positive ions than negative ones. The pale band is the Debye length. The number of ions in the picture is not to scale.
:::

::: example ex:dhm-charges (How crowded is it?)
**How many charges sit on one nanometre of the helix, and how many of them does one charge feel?** *Each pair has two phosphates, and the pairs are 0.332 nm apart.*

*On one nanometre:* $2/0.332 = 6.0$. The gene of insulin has 1431 pairs. It is 475 nm long, with 2860 charges on it.

*Who feels whom?* A charge is felt up to about one Debye length. At 0.15 mol/L of salt this is $0.304/\sqrt{0.15} = 0.78$ nm. Along the axis this is a little more than two pairs to each side. At 0.01 mol/L it is $0.304/\sqrt{0.01} = 3.0$ nm, or nine pairs to each side.

*So* in thin salt water each phosphate has about four times as many neighbours to quarrel with. And in pure water there is hardly any cloud. The only positive ions are those that the DNA has brought along itself, one for each phosphate.
:::

Why does this *open* the helix? Compare the two states. In the helix the two lines lie 2 nm apart, side by side. After the melting each strand is on its own. It has only half of the charges, and it is soft, so it can bend its charges away from each other. Opening is a relief. In much salt the relief is small, because the cloud had hidden the charges anyway. In little salt it is large. *Salt does not glue the strands. It takes away a reason to leave.*

There is a second way to tell it, and it gives the same answer. A helix with its dense charge holds a crowd of positive ions close to it. When it melts, a part of the crowd is set free into the water. In thin salt water this is a great gain in freedom, for the water is nearly empty. In thick salt water it is a small gain, for the ions go from one crowd into another. You know this kind of thinking from the vapour over a liquid: it is easier to leave for an empty room.

## The sum with salt {#sec:dhm-sum-with-salt}

The second story gives a formula at once. The gain of a particle that goes into a solution of concentration $c$ changes with $-R\ln c$. If each step of the helix sets free the same small share of an ion, the entropy of the sum gets one more term.

::: law law:dhm-salt (Salt and the helix) {lean="none: a rule fitted to measured melting curves"}
For a short helix with $n$ steps, in water with $c$ of single positive ions between 0.01 and 1 mol/L, the enthalpy stays the same and the entropy of forming the helix is

$$ \Delta S^\circ(c) = \Delta S^\circ(1\ \text{mol/L}) + \qty{1.54}{}\ \mathrm{J/(mol\,K)} \cdot n \ln\frac{c}{1\ \text{mol/L}} . $$ {#eq:dhm-salt}
:::

The number 1.54 is the result of a fit to 26 short helices, and SantaLucia gives an error of more than a quarter for it [@santalucia1998]. Divide it by $R$ and you get 0.19. So in this rule each step sets free about one fifth of an ion. Do not look for the fifth of an ion under a microscope. It is a mean over a cloud.

The logarithm of a number below one is negative. So with less salt $\Delta S^\circ$ gets more negative, the helix is worth less, and @eq:dna-melt gives a lower temperature. This is the riddle of the first page, in one line.

::: example ex:dhm-salt (Twenty letters in four waters)
**At which temperatures does the helix of AGCCTTTGTGAACCAACACC melt in 1, 0.15, 0.05 and 0.01 mol/L of salt, with 1 µmol/L of strands?** *First the sum over the steps, then the salt, then the formula.*

*The sum.* The helix has $n = 19$ steps, one end with A and one end with C. In 1 mol/L the table gives −646.0 kJ/mol for the enthalpy and −1741.4 J/(mol K) for the entropy. (A program added them with one more digit. By hand you may get 0.2 more.)

*The strands.* They are two different ones, so $R\ln(C/4) = 8.314 \times \ln(2.5\times10^{-7}) = -126.4$ J/(mol K).

*The salt* gives $1.54 \times 19 \times \ln c = 29.3 \ln c$.

| $c$, mol/L | $29.3 \ln c$, J/(mol K) | all of $\Delta S$, J/(mol K) | $T_\mathrm{m}$ |
| ---: | ---: | ---: | ---: |
| 1 | 0 | −1867.8 | 72.7 °C |
| 0.15 | −55.5 | −1923.3 | 62.7 °C |
| 0.05 | −87.6 | −1955.4 | 57.2 °C |
| 0.01 | −134.7 | −2002.5 | 49.5 °C |

*Check one line.* $646{,}000/1955.4 = 330.4$ K, and this is 57.2 °C.

*The size.* From the first line to the last one, a hundred times less salt costs 23 degrees. And the sea? It has 0.47 mol of $\ce{Na+}$ in a kilogram [@wikipediaseawater2026]. This gives 69 °C.
:::

::: figure fig:dhm-melting-and-salt {fig=b3-02-melting-and-salt interactive=slide-the-salt width=1}
The melting temperature of the twenty pairs against the salt, on a logarithmic axis. The line is nearly straight, and each factor of ten is worth about 11 degrees. Computed with @eq:dhm-salt. On the screen you move the salt and see the whole curve of melting go with it.
:::

In @fig:dhm-melting-and-salt equal *factors* make equal steps. It makes the same difference whether you go from 1 to 0.1 or from 0.1 to 0.01. For long helices the slope is steeper, about 16.6 degrees for each factor of ten [@wikipediahyperchromicity2026]. SantaLucia finds 11.7 for short ones and 16.2 for long ones [@santalucia1998]. A short helix has ends, and near an end there is less charge to hide.

And here is an answer that we still owe. Why should the salt change a *stacking* that has no charge in it? In the experiment with the cut strand the stacking got better with more salt, by about 1.7 kJ/mol from 0.015 to 0.1 mol/L [@yakovchuk2006]. When two plates close up, the phosphates beside them come closer too. You cannot have the faces without the charges. The number that we call stacking has both in it.

## Two charges on one ion {#sec:dhm-magnesium}

::: figure fig:dhm-magnesium {fig=b3-02-magnesium-sits-closer width=1}
Single ions make a loose cloud. An ion with two charges is held more tightly and counts for more, although there is much less of it.
:::

So far all positive ions had one charge. Magnesium has two. It is drawn to a phosphate twice as strongly, and it can stand between two of them. A little of it does the work of much sodium. A group around Richard Owczarzy measured many helices in mixed salts and gives a simple test [@owczarzy2008]. Take the root of the magnesium concentration and divide it by the concentration of the single ions, both in mol/L. Below 0.22 you may forget the magnesium. Above it the magnesium has the larger say.

Try it with the sea: $\sqrt{0.053}/0.47 = 0.49$ [@wikipediaseawater2026]. There is nine times more sodium than magnesium in sea water, and yet the magnesium decides. Our formula with $\ln c$ knows nothing of this. *Ask which ions are in the glass before you use the formula.*

::: check chk:dhm-two-salts
::: figure fig:dhm-check-salts {fig=b3-02-check-two-salts width=1}
The same helix in two waters. Each curve shows the share of open helices. Computed.
:::

1. Which of the two curves in @fig:dhm-check-salts belongs to the water with more salt?
2. They lie 11 degrees apart. By which factor do the two salts differ?
3. Somebody heats both waters to 58 °C. What does he find in each of them?
4. How would you melt a helix at 37 °C, where you may change only the water and not the temperature?
:::
