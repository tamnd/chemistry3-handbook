---
title: Strong is not concentrated
---

Think of two open bottles side by side, a litre in each. This is an experiment on paper. One has vinegar, with \qty{0.83}{mol/L} of ethanoic acid. The other has hydrochloric acid, diluted with water until its pH is that of the vinegar, 2.42. A strip of pH paper cannot tell the two apart, and neither can cabbage juice.

Baking soda can. It takes protons, one for each unit of $\ce{NaHCO3}$. In our thoughts it falls in, a little at a time, until nothing fizzes any more. The hydrochloric acid is finished after \qty{0.32}{g}, less than a tenth of a teaspoon. The vinegar goes on and on, and it takes \qty{70}{g}. Two bottles with the same pH, and one of them has 220 times as much acid. Where was it hiding?

## Most of it had not started {#sec:pro-same-ph}

The pH counts the protons that sit on water *now*. It does not see the ones that are still at home on their acid. @fig:pro-same-ph-two-bottles shows a sample of each bottle, with the water left out.

::: figure fig:pro-same-ph-two-bottles {fig=p2-08-same-ph-two-bottles width=1}
Two solutions with the same pH. For each oxonium ion the vinegar has 218 molecules of ethanoic acid that are still whole. The hydrochloric acid has none. Water is left out. The numbers are from @sec:pro-by-hand.
:::

In both boxes there is one oxonium ion. In the left box this is all there is, with the chloride ion that it left. In the right box it stands in a crowd of whole molecules, each with its proton. Take the one free proton away, and one of the molecules gives another. So the baking soda empties the crowd in the end, and the pH paper never knew that the crowd was there.

Chapter 2 saw the same thing with a lamp. It glows with hydrochloric acid, and with ethanoic acid of the same concentration it is dim, because few molecules have made ions.

## Two questions, not one {#sec:pro-two-questions}

You can ask two things about an acid in water.

How much of it is there? The answer is a concentration $c$, in mol/L. It counts all the acid that was put in, whole or split. A solution with a large $c$ is [concentrated]{.idx}, and one with a small $c$ is [dilute]{.idx}. You change it with a jug of water.

What part of it has given its proton? The answer is a fraction, the degree of dissociation $\alpha$ of Chapter 5. In a [strong acid]{.idx} all of it has, so $\alpha = 1$. In a [weak acid]{.idx} only a part has. This is a property of the molecule, and no jug of water makes a weak acid strong. @fig:pro-strong-weak-grid shows the four cases.

::: figure fig:pro-strong-weak-grid {fig=p2-08-strong-weak-grid width=1}
Two questions make four boxes. Go to the right, and there is more acid. Go down, and a smaller part of it is split. Water is left out. The weak acid here is made up. It splits far more than ethanoic acid does, so that you can count.
:::

In daily speech "strong" means both, as in strong coffee. Here it means the row of @fig:pro-strong-weak-grid and never the column. Compare the two boxes that people mix up. The strong acid that is dilute has five oxonium ions, and so has the weak acid that is concentrated. Same pH, different bottle.

Look down the dilute column, and then the concentrated one. Of the dilute weak acid 40 percent is split, and of the concentrated one 20 percent. So the part that splits is not a fixed number either. What is fixed?

## The constant of an acid {#sec:pro-constant}

The equilibrium is. An acid $\ce{HA}$ and water make a reaction like those of Chapter 5,
$$ \ce{HA(aq) + H2O(l) <=> H3O+(aq) + A-(aq)}, $$
and the reaction has a constant.

::: definition def:pro-ka (Acid constant) {lean="none: a definition, with nothing to prove"}
The **acid constant** of $\ce{HA}$ is the equilibrium constant of its reaction with water, without the water:
$$ K_\mathrm{a} = \frac{[\ce{H3O+}]\,[\ce{A-}]}{[\ce{HA}]}, \qquad \mathrm{p}K_\mathrm{a} = -\log_{10} K_\mathrm{a}, $$ {#eq:pro-ka}
with each concentration divided by \qty{1}{mol/L}. It depends on the acid and on the temperature, and hardly on how much acid there is.
:::

Test it on the weak acid of @fig:pro-strong-weak-grid. In @fig:pro-count-the-constant its particles stand in the formula. Count in units of one particle for each box. The concentrated box has $5 \times 5/20 = 1.25$, and the dilute box $2 \times 2/3 = 1.33$. With whole particles you cannot come nearer. The part that is split doubled, and the constant stayed.

::: figure fig:pro-count-the-constant {fig=p2-08-count-the-constant width=1}
The acid constant, counted with the particles of the two boxes. Above the line are the oxonium ions and the ions of the base, and below it are the whole molecules.
:::

Ethanoic acid has $\mathrm{p}K_\mathrm{a} = 4.76$ at 25 °C [@iupac2026], so
$$ K_\mathrm{a} = 10^{-\qty{4.76}{}} = \qty{1.74e-5}{}. $$
A small $K_\mathrm{a}$ is a large $\mathrm{p}K_\mathrm{a}$, for the same reason as with pH. A step of one is again a factor of ten.

A weak acid is split only in part, so its constant has to come into the calculation. Most acids are weak. The strong ones make a short list: hydrochloric, hydrobromic and hydroiodic acid, nitric acid, perchloric acid, and sulfuric acid for its first proton. Each of them holds its proton less well than $\ce{H3O+}$ does. In water they all hand it over, so in water they all look equally strong. The acid that is left in the bottle is $\ce{H3O+}$ itself.

::: example ex:pro-strong (The pH of a strong acid)
What is the pH of hydrochloric acid with \qty{0.020}{mol/L}? All of it is split, so $[\ce{H3O+}] = 0.020$ and
$$ \mathrm{pH} = -\log_{10} \qty{0.020}{} = \qty{1.70}{}. $$
There is no equilibrium to solve. Compare ethanoic acid at the same concentration, with pH 3.24. It has 34 times fewer oxonium ions.
:::

::: example ex:pro-very-dilute (A strong acid that is hardly there)
Hydrochloric acid is diluted to \qty{1.0e-8}{mol/L}. Is the pH 8? Then you would have made a base by adding water to an acid. What went wrong?

The water was forgotten. It brings about ten times more oxonium than this acid does. Write $c$ and $h$ for the numbers of mol/L of the acid and of the oxonium. The charges must balance, so $h = c + [\ce{OH-}]$, and $[\ce{OH-}] = K_\mathrm{w}/h$:
$$ h = c + \frac{K_\mathrm{w}}{h} \quad\Rightarrow\quad h^2 - c\,h - K_\mathrm{w} = 0. $$
The positive root is
$$ h = \frac{c + \sqrt{c^2 + 4K_\mathrm{w}}}{2} = \frac{\qty{1.0e-8}{} + \sqrt{(\qty{1.0e-8}{})^2 + 4 \times \qty{1.0e-14}{}}}{2} = \qty{1.05e-7}{}, $$
and the pH is 6.98. This is a hair under 7, as it should be for a trace of acid. The water matters when $c$ is below about \qty{1e-6}{mol/L}. Above that you can leave it out. @fig:pro-very-dilute shows where the acid hands over to the water.
:::

::: figure fig:pro-very-dilute {fig=p2-08-very-dilute width=1}
The pH of hydrochloric acid that is made more and more dilute, computed at 25 °C. Without the ions of the water the line would run on into the bases. The two dots belong to @ex:pro-very-dilute.
:::

## The prediction settled {#sec:pro-settled}

::: example ex:pro-vinegar-hcl (Vinegar against hydrochloric acid)
Vinegar with \qty{0.83}{mol/L} has pH 2.42. Which concentration of hydrochloric acid has the same?

A strong acid is all split, so its concentration is its oxonium:
$$ c = 10^{-\qty{2.42}{}} = \qty{0.0038}{}, $$
in mol/L. The ratio is
$$ \frac{\qty{0.83}{}}{\qty{0.0038}{}} = 218, $$
or about 220. The hydrochloric acid holds less than a hundredth of what the vinegar holds, and in fact less than a two-hundredth. Did you choose this answer at the start of the chapter? Most people who miss it think that the pH says how much acid is in the bottle.
:::

The masses of baking soda at the top come from here. Its molar mass is \qty{84.0}{g/mol}. The first bottle needs $\qty{0.0038}{mol} \times \qty{84.0}{g/mol} = \qty{0.32}{g}$, and the second one $\qty{0.83}{mol} \times \qty{84.0}{g/mol} = \qty{70}{g}$ (@fig:pro-soda-for-two).

::: figure fig:pro-soda-for-two {fig=p2-08-soda-for-two width=1}
One litre of each solution, and the baking soda that uses up all of its acid. The areas of the two squares are in the ratio of the masses.
:::

Which of the two would harm your skin more? They have the same pH, and neither does much harm in a moment. What makes the bottle from the chemist dangerous is a third thing. It is strong *and* concentrated, with a few thousand times more acid in each litre than our bottle has. And *weak* is no promise either. Hydrofluoric acid is weak, and it can kill through the skin (@sec:pro-halogens). A label that says "acid" tells you nothing about all this. Read which acid it is, the warnings, and the concentration.

## Bases have the same two questions {#sec:pro-bases}

Sodium hydroxide is a [strong base]{.idx}. Its crystal is made of $\ce{Na+}$ and $\ce{OH-}$, and in water all of it comes apart. A solution with 0.020 mol/L has $\mathrm{pOH} = 1.70$ and pH 12.30.

Ammonia is a [weak base]{.idx}. It has no hydroxide to give. It has to take a proton from water first:

::: reaction rxn:pro-ammonia-water (Ammonia in water)
$$
\ce{NH3(aq) + H2O(l) <=> NH4+(aq) + OH-(aq)}
$$
:::

Its constant is the [base constant]{.idx} $K_\mathrm{b} = [\ce{NH4+}][\ce{OH-}]/[\ce{NH3}]$. You need no second table for it.

::: derivation der:pro-pka-pkb (An acid and its base share one number) {lean="none: a product of two fractions and one logarithm"}
Take any pair $\ce{HA}$ and $\ce{A-}$. Multiply the constant of the acid by the constant of its base:
$$ K_\mathrm{a} K_\mathrm{b} = \frac{[\ce{H3O+}][\ce{A-}]}{[\ce{HA}]} \times \frac{[\ce{HA}][\ce{OH-}]}{[\ce{A-}]} = [\ce{H3O+}][\ce{OH-}] = K_\mathrm{w}. $$ {#eq:pro-ka-kb}
The acid and the base cancel, and only the ions of water are left. Take the logarithm and turn the signs:
$$ \mathrm{p}K_\mathrm{a} + \mathrm{p}K_\mathrm{b} = \qty{14.00}{} \quad\text{at 25 °C}. $$
Nothing was assumed but the two equilibria and the one of water, so this holds for each pair in water. At another temperature the sum is another $\mathrm{p}K_\mathrm{w}$.
:::

The product is fixed, so when one goes up the other goes down. A stronger acid leaves a weaker base. Think of it as a tug at one proton: the base that holds it badly made a good acid. @fig:pro-pka-ruler shows fifteen pairs on one ruler.

::: figure fig:pro-pka-ruler {fig=p2-08-pka-ruler width=1}
Fifteen acids and their bases at 25 °C. In each line the two numbers add up to 14. The organic acids and methylammonium are from the dataset of IUPAC [@iupac2026]. The others are computed from the table of Gibbs energies of the NBS [@wagman1968]. The value 0.51 is given as approximate there. The strong acids are below the ruler.
:::

At the lower end the bases are so weak that they do nothing in water. Chloride, the base of $\ce{HCl}$, is lower still, and salt water is neutral. At the upper end stands phosphate, which is almost as good a base as hydroxide. Carbonate, the washing soda, is not far below it.

The ruler also says which way a reaction goes. An acid gives its proton to each base that stands *above* its line. Ethanoic acid at 4.76 gives to hydrogencarbonate at 6.37, and that is why vinegar and baking soda fizz. It does not give to chloride, and table salt in vinegar does nothing.

::: check chk:strong-is-not-concentrated
1. A bottle holds 0.001 mol/L of nitric acid, another 5 mol/L of ethanoic acid. Which is the strong one, and which is the concentrated one?
2. In a box you count 8 whole molecules of an acid, 4 oxonium ions and 4 of the ions $\ce{A-}$. What part is split? Add water until the box is three times as large. Does the number of whole molecules go up or down?
3. The $\mathrm{p}K_\mathrm{a}$ of $\ce{NH4+}$ is 9.25. What is $K_\mathrm{b}$ of ammonia?
4. Does sodium ethanoate, $\ce{CH3COONa}$, make water acidic, basic or neither?
:::

We used the pH of vinegar all through this section, and we took it as given. After the next section you can compute it from 0.83 and 4.76.
