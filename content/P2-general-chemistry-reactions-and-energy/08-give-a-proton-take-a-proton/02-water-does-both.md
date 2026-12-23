---
title: Water does both
---

Take everything out of the glass but the water. No acid, no base, no salt. A sensitive meter still shows a tiny electric current. Something in the water carries charge, and there is nothing there but $\ce{H2O}$. What can it be?

You have the answer already, in two halves. Water takes a proton from ethanoic acid. Water gives a proton to ammonia. So put two molecules of water side by side, and let one of them play each part:

::: reaction rxn:pro-water-water (Water with water)
$$
\ce{H2O(l) + H2O(l) <=> H3O+(aq) + OH-(aq)}
$$
:::

A particle that can do both is called [amphoteric]{.idx}. In pure water each oxonium ion has a hydroxide ion that it was made with, so there are as many of one as of the other. This is the [autoionization of water]{.idx}.

## One pair in 550 million {#sec:pro-one-pair}

How many pairs are there? At 25 °C a litre of pure water has \qty{1.0e-7}{mol} of oxonium ions and \qty{1.0e-7}{mol} of hydroxide ions [@iapws2024, Table 3]. The same litre weighs 997 g [@nistfluid2026], and that is 55.3 moles of water. Divide, and you find one pair among $5.5\times10^8$ molecules.

Let one molecule be a square, one millimetre wide. Then $5.5\times10^8$ of them fill a floor of 23.5 m by 23.5 m, as in @fig:pro-water-ions-count. On this whole floor one square is $\ce{H3O+}$, and one is $\ce{OH-}$. You could spend a week on your knees and find neither.

::: figure fig:pro-water-ions-count {fig=p2-08-water-ions-count width=1}
If a molecule of water were a square of 1 mm, there would be one oxonium ion and one hydroxide ion on this floor. The floor has a line at each metre, and the person is 1.7 m tall. The part at the right is enlarged.
:::

Rare does not mean few. One drop of water, 0.05 mL, still holds $3\times10^{12}$ ions of each kind. That is some hundreds of ions for each person on Earth, and it is why the meter sees a current.

## No ion lasts {#sec:pro-not-for-long}

The two marks on the floor do not stay. An oxonium ion that meets a hydroxide ion gives it the proton, and both are water again. In the 1950s Manfred Eigen found a way to time this. He disturbed the balance of the ions with a sudden push and watched it come back. Every meeting ends in water, he found, and the rate constant is \qty{1.4e11}{L/(mol s)} at 25 °C [@eigen1967, p. 193].

::: example ex:pro-how-long (How long does an ion last?)
At equilibrium ions are made as fast as they vanish. In pure water they vanish with the rate
$$ r = k_2[\ce{H3O+}][\ce{OH-}] = \qty{1.4e11}{L/(mol s)} \times (\qty{1.0e-7}{mol/L})^2 = \qty{1.4e-3}{mol/(L s)}. $$
There are \qty{1.0e-7}{mol/L} of oxonium ions, so an ion lasts about $t = \qty{1.0e-7}{mol/L} / \qty{1.4e-3}{mol/(L s)} = \qty{7.1e-5}{s}$, which is 71 µs.

There are 55.3 moles of water in a litre. A molecule therefore waits $\qty{55.3}{mol/L} / \qty{1.4e-3}{mol/(L s)} = \qty{39500}{s}$, about 11 hours, before it splits and gives a proton to a neighbour.
:::

So the floor is not a fixed pattern. A pair of marks goes out after some 70 millionths of a second, and at the same moment a new pair lights up somewhere else. The *number* of marks is what stays. Even in its short time a mark does not keep to one square, as you see next.

## The charge runs, the atoms stay {#sec:pro-relay}

The plus sign has a way to travel that a sodium ion does not have. Watch what happens in @fig:pro-proton-relay, where it stands at the end of a row of water molecules.

::: figure fig:pro-proton-relay {fig=p2-08-proton-relay width=1 interactive=proton-relay}
A chain of five water molecules and one proton too many. The charge goes from the left end to the right end in four steps. The marked proton moves once, to its neighbour. The lengths and the straight chain are a choice for the drawing.
:::

The first molecule gives a proton to the second. The second now has three hydrogen atoms, and it gives one to the third. It is a *different* proton. Four steps later the plus sign is eleven ångströms away, and no proton has gone further than one. Compare it with a row of people who pass buckets: the water arrives, and the people stay.

How short is the step of one proton? @fig:pro-hydronium-3d (a) shows an oxonium ion with its nearest neighbours. Each of its three protons points at the oxygen atom of a water molecule. Panel (b) has one of these three lines. The proton sits \qty{1.02}{Å} from its own oxygen atom and \qty{1.54}{Å} from the next one. To belong to the next one it must come as near as 1.02 there. So it moves by $1.54 - 1.02 = \qty{0.52}{Å}$, and the plus sign moves by the whole 2.56. The charge goes five times as far as the proton.

::: figure fig:pro-hydronium-3d {fig=p2-08-hydronium-3d width=1}
(a) An oxonium ion holds three water molecules. (b) One of its three lines, before and after the proton moves, with the lengths in ångströms. This is our own computation for one group in empty space, and no measurement. In (b) we kept the two oxygen atoms still. In the liquid these lengths change all the time.
:::

A sodium ion has to push its way through the crowd, with its coat of water around it. That is why protons get through water faster than other ions of their size and charge [@swanson2007].

Look at the last row of @fig:pro-proton-relay again. All the molecules now point the other way. The chain does not work a second time from the left until they turn round. In a real liquid the molecules turn and wander all the time, chains form and break, and the charge often goes back the way that it came. The figure shows one lucky run.

## One product for all solutions {#sec:pro-product}

The two ions make water when they meet. So put in more of one kind, and the other kind gets rarer, because each of its ions meets a partner sooner. How much rarer? Chapter 5 has the tool.

::: derivation der:pro-water (The ion product of water) {lean="none: two lines of algebra from the law of mass action"}
@rxn:pro-water-water has an equilibrium constant like each other reaction. Water itself does not appear in it, because the solution is nearly pure water and its amount per litre hardly changes. The two ions remain:
$$ K_\mathrm{w} = [\ce{H3O+}]\,[\ce{OH-}], $$ {#eq:pro-kw}
where each concentration is divided by \qty{1}{mol/L}, so that $K_\mathrm{w}$ is a pure number.

In pure water the ions come in pairs, so $[\ce{H3O+}] = [\ce{OH-}]$. With \qty{1.0e-7}{mol/L} of each,
$$ K_\mathrm{w} = (\qty{1.0e-7}{})^2 = \qty{1.0e-14}{} \quad\text{at 25 °C}. $$

Now add an acid or a base. The temperature is the same, so $K_\mathrm{w}$ is the same, and @eq:pro-kw still holds. What changes is only that the two factors are no longer equal.
:::

The product is called the [ion product of water]{.idx}. The number is from measurements. The international table for water gives $10^{-13.99}$ at 25 °C, and most experiments differ from the formula behind it by less than 0.05 in the exponent [@iapws2024, p. 5]. In a solution with much salt the ions feel each other, and the product of the concentrations drifts. Up to about \qty{0.1}{mol/L} we leave this out.

@fig:pro-kw-hyperbola draws the rule twice.

::: figure fig:pro-kw-hyperbola {fig=p2-08-kw-hyperbola width=1}
The same rule on two kinds of axes. (a) When one concentration doubles, the other one halves. (b) With a power of ten at each step the curve becomes a straight line, and the acid, the water and the base fit on one page. Computed from $K_\mathrm{w} = 1.0\times10^{-14}$.
:::

::: example ex:pro-other-ion (The hydroxide in an acid)
A bottle holds \qty{0.010}{mol/L} of hydrochloric acid, and each molecule of $\ce{HCl}$ has given its proton. How much hydroxide is in the bottle?

The acid gives $[\ce{H3O+}] = 0.010$. The water adds so little that we can forget it: its own share is the same as that of the hydroxide, and this is
$$ [\ce{OH-}] = \frac{K_\mathrm{w}}{[\ce{H3O+}]} = \frac{\qty{1.0e-14}{}}{\qty{0.010}{}} = \qty{1.0e-12}{}, $$
in mol/L. A drop of this acid, 0.05 mL, still has $5\times10^{-17}$ mol of hydroxide in it. That is thirty million ions.
:::

So there is no water without $\ce{H3O+}$, and none without $\ce{OH-}$. Many people think that an acid has only the one and a base only the other, and that neutral water has neither. Look at the curve again. It never touches an axis.

A solution is [acidic]{.idx} when it has more $\ce{H3O+}$ than $\ce{OH-}$, [basic]{.idx} when it has less, and [neutral]{.idx} when it has the same of both.

::: check chk:water-does-both
1. Lime water has $[\ce{OH-}] = \qty{0.040}{mol/L}$ at 25 °C. What is $[\ce{H3O+}]$?
2. You add a drop of acid to pure water. The amount of hydroxide falls. Where does it go?
3. A glass holds 250 mL of pure water. How many oxonium ions are in it? You pour half of the water away. What happens to their number, and what happens to $K_\mathrm{w}$?
4. In @fig:pro-proton-relay, how far would the marked proton go if the charge ran along a chain of a hundred molecules?
:::

We now write 0.010 for one bottle, $1.0\times10^{-7}$ for the next and $1.0\times10^{-12}$ for a third. The exponent does all the work. So we keep the exponent and drop the rest.
