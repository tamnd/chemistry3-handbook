---
title: The curve of a titration
---

In Chapter 2 sodium hydroxide fell into vinegar, and the flask turned pink from one drop to the next. We counted the millilitres and asked no more. How can one drop do so much, when hundreds of drops before it did nothing? Now you can follow the flask on its whole way.

## Four places on one curve {#sec:buf-four-places}

A flask holds 25.0 mL of ethanoic acid with \qty{0.10}{mol/L}, so \qty{2.5}{mmol}. A burette lets sodium hydroxide of the same concentration in. Try to sketch the pH before you look at @fig:buf-titration-weak.

::: figure fig:buf-titration-weak {fig=p2-09-titration-weak width=1 interactive=titration-weak}
Ethanoic acid and sodium hydroxide, computed. The boxes show the flask at the four dots. A grey ball with a small one is a molecule of the acid, a ball with a minus sign is an ethanoate ion, and a small dark ball is $\ce{OH-}$. Water and the sodium ions are left out.
:::

You know each of the four places already. Only the names are new.

*At the start* there is a weak acid and nothing else. That is Chapter 8, and the pH is 2.88.

*Half way*, at 12.5 mL, half of the acid has become ethanoate. Half and half is a buffer at its best place. So the pH is the $\mathrm{p}K_\mathrm{a}$, 4.76, and the curve is flat. All the hydroxide that falls in here is caught by the acid partner. Those are the hundreds of drops that seem to do nothing.

*At the equivalence point*, 25.0 mL, the last acid is gone. The flask holds ethanoate and sodium ions in water. Is it neutral now? You may expect 7, but look at the box. It is full of a base, a weak one. There are \qty{2.5}{mmol} in 50.0 mL, or \qty{0.050}{mol/L}, and $\mathrm{p}K_\mathrm{b} = 14.00 - 4.76 = 9.24$. The short formula of Chapter 8 gives $[\ce{OH-}] = \sqrt{10^{-9.24}\times0.050} = 5.4\times10^{-6}$, so the pOH is 5.27 and the pH is 8.73. *Equivalent* means equal amounts. It does not mean pH 7.

*Beyond it* the hydroxide has no partner left. It stays free, and the curve is nearly the curve of a strong base in water.

::: example ex:buf-titration (The two drops)
A drop is 0.05 mL. What is the pH one drop before the equivalence point, and one drop after it?

*Before*, at 24.95 mL, the hydroxide has made 24.95 parts of ethanoate, and 0.05 parts of the acid are left. The ratio is 499, so $\mathrm{pH} = 4.76 + \log_{10} 499 = 7.46$.

*After*, at 25.05 mL, one drop is too much. It holds $0.05 \times 0.10 = \qty{0.005}{mmol}$ of $\ce{OH-}$ in 50.05 mL, and this is \qty{0.00010}{mol/L}. The pOH is 4.00 and the pH is 10.00.

Two drops, and two and a half steps. Now go back to the middle of the curve. There two drops, from 12.45 to 12.55 mL, change the pH by $\log_{10}\frac{12.55}{12.45} - \log_{10}\frac{12.45}{12.55} = 0.007$. The same drops, and more than 300 times less effect.
:::

@fig:buf-two-drops puts the two places side by side.

::: figure fig:buf-two-drops {fig=p2-09-two-drops width=1}
The same two drops at two places of the curve, computed. Both graphs have the same scales. The grey band is the volume of the two drops, 0.10 mL.
:::

## Half the way tells you which acid it is {#sec:buf-half-way}

The jump tells you *how much* acid there was. The flat part tells you *which* acid, or at least it gives a strong hint. @fig:buf-half-way shows how to read both.

::: figure fig:buf-half-way {fig=p2-09-half-way width=0.85}
An acid from a bottle without a label, in a laboratory: 20.0 mL of it, with sodium hydroxide of 0.100 mol/L. Computed, not measured. Find the jump, go back to half of its volume, go up to the curve, and read the pH.
:::

The jump is at 18.4 mL. So the acid had $18.4 \times 0.100 = \qty{1.84}{mmol}$, and its concentration is $1.84/20.0 = \qty{0.0920}{mol/L}$. Half of 18.4 is 9.2, and there the pH is 3.83. That is the $\mathrm{p}K_\mathrm{a}$ of lactic acid, the acid of sour milk (at 31 °C [@iupac2026]). Methanoic acid has 3.74, which is close, so a careful chemist would do one more test.

Notice what you did not need. You did not need the concentration to get the $\mathrm{p}K_\mathrm{a}$, because at half way the ratio is 1 for any amount. A more careful version of this, with a good pH meter and a correction for the ions, is one of the ways to measure an acid constant.

## Which dye shows the end? {#sec:buf-which-dye}

A strong acid has a curve too. In @fig:buf-strong-weak-dyes hydrochloric acid starts lower and stays low. But look where it jumps. At the same 25.0 mL.

::: figure fig:buf-strong-weak-dyes {fig=p2-09-strong-weak-dyes width=1}
Two acids with the same concentration, 0.10 mol/L, and the same volume, 25.0 mL. The grey bands show where three dyes change their colour [@pubchem2026]. The shades at the right are drawn, not measured.
:::

Are you surprised? The strong acid has about 76 times more free $\ce{H3O+}$ at the start. But the hydroxide does not ask who is free. When it takes one, the acid gives the next. In the end it takes *all* the protons that the acid can give, and both flasks have \qty{2.5}{mmol} of them. A titration counts protons. It does not measure strength.

Between the two curves lies the choice of the dye. An indicator is a weak acid itself, $\ce{HIn}$, and its two forms have two colours:

$$ \ce{HIn + H2O <=> In- + H3O+} $$ {#eq:buf-indicator}

So @eq:buf-ratio holds for it as well. Each dye has its own $\mathrm{p}K_\mathrm{a}$, and around it the colour goes over from one to the other. For the eye this takes about two steps of pH. Methyl red goes from red to yellow [@hlaoperm2021] between 4.2 and 6.2. Bromothymol blue goes from yellow to blue between 6.0 and 7.6. Phenolphthalein goes from no colour to pink between 8.2 and 9.8. Other tables have borders that differ by a few tenths, because people do not agree on when a colour begins.

What does a good dye do? It must change on the steep part of *your* curve. For hydrochloric acid all three will do. The curve runs through all the bands between 24.97 and 25.03 mL, less than two drops. For ethanoic acid take methyl red, and the flask begins to change at 5.4 mL and ends at 24.1 mL. The colour creeps along, and nobody can say where the end is. Bromothymol blue starts at 23.6 mL, still too early. Phenolphthalein goes over between 24.99 and 25.03 mL, within one drop. That is why it was the dye for the vinegar.

And why only a few drops of the dye? Because it is an acid. A spoonful would need hydroxide of its own, and you would count it.

## Three protons, never three jumps {#sec:buf-many-protons}

Some acids have more than one proton. Phosphoric acid and citric acid both have three. Do you see three jumps? @fig:buf-many-protons says no, twice.

::: figure fig:buf-many-protons {fig=p2-09-many-protons width=1}
Two acids with three protons, 25 mL with 0.10 mol/L, computed from their three constants [@iupac2026]. Each proton needs 25 mL of the base.
:::

Phosphoric acid has $\mathrm{p}K_\mathrm{a}$ values of 2.15, 7.21 and 12.34. The first two protons go one after the other, and each jump tells you that one kind is used up. Between them, at 37.5 mL, sits the buffer of $\ce{H2PO4-}$ and $\ce{HPO4^2-}$ at pH 7.21. But where is the third jump, at 75 mL? The third proton is held so tightly that hydroxide and phosphate share it. The pH is at 12 by then, and we are in the wall of @fig:buf-capacity-curve, where more base changes little.

Citric acid is the other way round. Its values, 2.96, 4.38 and 5.68, lie so close together that the second proton starts to leave before the first ones have all gone. Three buffers overlap and make one long slope. Only the last proton has a jump behind it. So one jump does not mean one proton. If you know that it is citric acid, and you stop at the jump, divide the amount of base by three. With phosphoric acid it depends on the jump at which you stop.

::: check chk:titration-curves
1. 20.0 mL of an unknown acid need 30.0 mL of sodium hydroxide with \qty{0.10}{mol/L}. At 15.0 mL the pH is 4.2. What are the concentration and the $\mathrm{p}K_\mathrm{a}$?
2. Ammonia with \qty{0.10}{mol/L} is titrated with hydrochloric acid of the same concentration. Is the pH at the equivalence point above or below 7? Which of the three dyes would you take?
3. Somebody pours 50 mL of water into the flask with the ethanoic acid before he starts. Does the jump move? Does the first pH move? Does the pH half way move?
4. At which place of the curve of ethanoic acid is the capacity smallest, and why is that good for the chemist?
:::

A flask with a buffer is closed. What goes in stays in, and one day the partner is used up. Your blood takes in acid all day long, year after year. Why is its partner never used up?
