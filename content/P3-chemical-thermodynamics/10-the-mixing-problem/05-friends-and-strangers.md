---
title: Friends and strangers
---

Alcohol and water mix in every proportion. Oil and water do not mix at all, however long you shake. And between the two there are pairs that do both. Aniline and hexane, for example, make one clear liquid when they are warm. Let them cool below about 60 °C, and the glass turns cloudy and then parts into two layers [@ict1928, page 397]. The molecules are the same at 65 °C and at 50 °C. What decides?

The Gibbs energy decides. At constant temperature and pressure it goes down until it cannot fall further. So we need the $G$ of the mixture, compared with the $G$ of the two liquids in two bottles.

## What mixing gives {#sec:mix-g-of-mixing}

::: derivation der:mix-g-of-mixing (The Gibbs energy of mixing) {lean="none: a sum of chemical potentials, with nothing beyond the definitions of the chapter"}
We take $x_\mathrm{A}$ mol of A and $x_\mathrm{B}$ mol of B, together 1 mol, and pour them together at constant $T$ and $p$.

*Step 1. Before.* Each substance is pure, and its price for one mole is $\mu^*$. So $G$ before is $x_\mathrm{A}\mu_\mathrm{A}^* + x_\mathrm{B}\mu_\mathrm{B}^*$.

*Step 2. After.* Chapter 7 shows that the $G$ of a mixture is the sum of amount times price, with the prices in the mixture: $x_\mathrm{A}\mu_\mathrm{A} + x_\mathrm{B}\mu_\mathrm{B}$.

*Step 3. Subtract, and put in the activities* counted from the pure liquids, $\mu - \mu^* = RT\ln a$:
$$ \Delta_\mathrm{mix}G_\mathrm{m} = RT\,(x_\mathrm{A}\ln a_\mathrm{A} + x_\mathrm{B}\ln a_\mathrm{B}). $$ {#eq:mix-delta-g}

*Step 4. Split each logarithm* with $a = \gamma x$:
$$ \Delta_\mathrm{mix}G_\mathrm{m} = RT\,(x_\mathrm{A}\ln x_\mathrm{A} + x_\mathrm{B}\ln x_\mathrm{B}) + RT\,(x_\mathrm{A}\ln\gamma_\mathrm{A} + x_\mathrm{B}\ln\gamma_\mathrm{B}). $$ {#eq:mix-two-parts}

The first bracket is the same for all mixtures. The second one holds everything that is special, and it is $g$ from @eq:mix-g-reduced.
:::

Look at the first part. It is the whole answer for an ideal solution, and it is always negative, because the logarithm of a fraction is negative. At half and half and 35 °C it is $-RT\ln 2 = -1.78$ kJ/mol. How does it change with the temperature? The slope of $G$ with $T$ is minus the entropy (Chapter 6), so

$$ \Delta_\mathrm{mix}S_\mathrm{m} = -R\,(x_\mathrm{A}\ln x_\mathrm{A} + x_\mathrm{B}\ln x_\mathrm{B}), \qquad \Delta_\mathrm{mix}H_\mathrm{m} = \Delta_\mathrm{mix}G_\mathrm{m} + T\Delta_\mathrm{mix}S_\mathrm{m} = 0. $$ {#eq:mix-ideal-entropy}

An ideal mixture forms with no heat at all. It forms only because there are more ways to arrange two kinds of molecules than one (@fig:mix-g-of-mixing). It is the same entropy as for two gases in Chapter 7, and the count of ways in @sec:why-gas-expands is behind it.

::: figure fig:mix-g-of-mixing {fig=p3-10-g-of-mixing width=1}
Mixing 1 mol of an ideal pair at 35 °C. The heat is zero, and all of the fall comes from the entropy. The curve starts straight down at both ends: the first drop of a stranger always lowers $G$.
:::

The second part has a name of its own, the [excess Gibbs energy]{.idx}:

$$ G_\mathrm{m}^\mathrm{E} = RT\,(x_\mathrm{A}\ln\gamma_\mathrm{A} + x_\mathrm{B}\ln\gamma_\mathrm{B}). $$ {#eq:mix-excess}

::: example ex:mix-excess (How much do chloroform and acetone gain?)
In the table of 1900 the mixture with $x_\mathrm{A} = 0.5812$ has the parts 139.9 and 108.5 mmHg, at $T = \qty{308.32}{K}$. The coefficients are $\gamma_\mathrm{A} = 139.9/(293.1\,x_\mathrm{A}) = 0.821$ and $\gamma_\mathrm{B} = 108.5/(344.5\,(1 - x_\mathrm{A})) = 0.752$. The excess is

$$ G_\mathrm{m}^\mathrm{E} = \const{R}\,T\,(x_\mathrm{A}\ln\gamma_\mathrm{A} + (1 - x_\mathrm{A})\ln\gamma_\mathrm{B}) = \qty{-0.60}{kJ/mol}. $$

*Compare.* The ideal part at this composition is $\const{R}\,T\,(x_\mathrm{A}\ln x_\mathrm{A} + (1 - x_\mathrm{A})\ln(1 - x_\mathrm{A})) = \qty{-1.74}{kJ/mol}$. So the attraction between the strangers adds a third to what the entropy gives. The energy of one hydrogen bond is many times larger, but not every molecule has one, and the bond costs entropy.
:::

One such number for each measured mixture gives @fig:mix-excess-of-g. It has all three pairs of 1900.

::: figure fig:mix-excess-of-g {fig=p3-10-excess-of-g width=1}
The excess Gibbs energy of three mixtures, computed from the pressures of 1900 [@zawidzki1900]. Below zero the strangers hold harder than the friends, above zero less hard.
:::

## One number for a pair {#sec:mix-regular}

The three curves in @fig:mix-excess-of-g look like flat arches. The simplest arch that is zero at both ends is $x_\mathrm{A}x_\mathrm{B}$ times a constant. Can we say why the excess has this form?

::: model mod:mix-regular (The regular solution) {lean="none: a model with assumptions that the text tests against data"}
The molecules of A and B have the same size and are mixed by chance. Only neighbours attract each other, and a pair AB may hold harder or less hard than the pairs AA and BB. Then
$$ G_\mathrm{m}^\mathrm{E} = \Omega\,x_\mathrm{A}x_\mathrm{B}, $$ {#eq:mix-regular}
with one constant $\Omega$, in kJ/mol, for the pair of liquids.
:::

Here is the reason. Pick a pair of neighbours. If the molecules are mixed by chance, the first is A with the chance $x_\mathrm{A}$ and the second is B with the chance $x_\mathrm{B}$, or the other way round. So the share of unlike pairs is $2x_\mathrm{A}x_\mathrm{B}$. To make one mole of unlike pairs you take apart half a mole of AA and half a mole of BB, and the energy for this exchange is the same each time. All constants together, with the number of neighbours, go into $\Omega$. It is negative when the unlike pairs hold harder than the mean of the like ones. It is positive when they hold less, and zero for an ideal solution.

The model has a weak place in its first sentence. If unlike pairs hold much harder, the molecules are not mixed by chance. So we expect it to be good for a small $\Omega$ and rough for a large one. For carbon disulfide and acetone the excess at $x = 0.4933$ is +1.022 kJ/mol, so $\Omega = 1.022/(0.4933 \times 0.5067) = 4.09$ kJ/mol. At $x = 0.0624$ the same step gives 4.5, and at $x = 0.9692$ it gives 5.6. One number is good to about a third over the whole range.

## The hump {#sec:mix-hump}

Now the two parts fight. The entropy pulls the curve of $G$ down, most steeply at the ends. A positive $\Omega$ pushes its middle up:

$$ \Delta_\mathrm{mix}G_\mathrm{m} = RT\,(x_\mathrm{A}\ln x_\mathrm{A} + x_\mathrm{B}\ln x_\mathrm{B}) + \Omega\,x_\mathrm{A}x_\mathrm{B}. $$ {#eq:mix-regular-g}

When $\Omega$ is large enough, the curve gets a hump (@fig:mix-two-valleys-two-liquids). Think of a mixture on top of the hump. It can part into two mixtures, one on each side. The $G$ of the two together lies on the straight line between their points, and this line runs *below* the hump. So the mixture parts by itself. It goes on until the straight line lies as low as it can, and then the line touches the curve at two points: a common tangent. Those two compositions are the two layers in the glass.

::: figure fig:mix-two-valleys-two-liquids {fig=p3-10-two-valleys-two-liquids width=1}
The curve of $G$ for a pair with $\Omega = 2.5\,RT$. A mixture at M is higher than the straight line below it. It parts into the two compositions where the tangent touches, 0.145 and 0.855.
:::

Why must it be a tangent, and one for both? The two ends of a tangent to this curve are the two values of $\mu - \mu^*$, counted from the pure liquids (Chapter 7 did it for volumes, and the same drawing works here). One tangent for two layers means that A has the same $\mu$ in both layers, and B too. This is the condition for no net change. If you could only taste $\mu$ and nothing else, you could not tell the layers apart.

::: derivation der:mix-parting (When does the hump appear?)
We want the smallest $\Omega$ that makes two layers. We write $x$ for $x_\mathrm{A}$ and $1 - x$ for $x_\mathrm{B}$.

*Step 1. A curve with a hump bends downwards somewhere.* A curve without one bends upwards everywhere. So look at the sign of the second derivative.

*Step 2. The first derivative.* The term $x\ln x$ has the slope $\ln x + 1$, and $(1-x)\ln(1-x)$ has the slope $-\ln(1-x) - 1$. The product $x(1-x)$ has the slope $1 - 2x$. Together
$$ \frac{\mathrm{d}\,\Delta_\mathrm{mix}G_\mathrm{m}}{\mathrm{d}x} = RT\ln\frac{x}{1-x} + \Omega\,(1 - 2x). $$ {#eq:mix-first-slope}

*Step 3. The second derivative.* The logarithm $\ln x - \ln(1-x)$ has the slope $1/x + 1/(1-x) = 1/(x(1-x))$, so
$$ \frac{\mathrm{d}^2\Delta_\mathrm{mix}G_\mathrm{m}}{\mathrm{d}x^2} = \frac{RT}{x(1-x)} - 2\Omega. $$

*Step 4. Find the place that bends first.* The product $x(1-x)$ is largest in the middle, where it is 1/4. There the first term is smallest, $4RT$. The curve bends down there as soon as $4RT < 2\Omega$, that is
$$ \Omega > 2RT. $$ {#eq:mix-hump}

*Step 5. Turn it round.* For a pair with a given positive $\Omega$ there is a temperature above which it mixes in all proportions:
$$ T_\mathrm{c} = \frac{\Omega}{2R}. $$ {#eq:mix-critical}

*Check the sign.* A negative $\Omega$ can never be larger than $2RT$. Liquids that attract each other harder than themselves always mix, and so does an ideal pair.
:::

::: lean der:mix-parting
**A computer checked this.** Lean checked the border from both sides. For $\Omega \leq 2RT$ the curve bends upward from one end to the other. For $\Omega > 2RT$ it does not, however small the difference is. The same proof gives @eq:mix-critical. Whether two real liquids follow the model of the regular solution, only an experiment can say.
:::

The curve is the same on both sides of the middle, so the common tangent is level, and the two layers lie at the bottoms of the two valleys. There the slope of @eq:mix-first-slope is zero. @fig:mix-parting-with-temperature has the result for all temperatures: a region in which one liquid becomes two. Inside it every glass parts in the end, and the two layers have the compositions at the edges of the region. Near an edge a first drop of the new layer must form before anything happens, and that can take long. The rule for "how much of each layer" is the lever rule, and Volume P18 uses it on every page.

::: figure fig:mix-parting-with-temperature {fig=p3-10-parting-with-temperature width=1}
Left: the region of two layers in the model, with the temperature divided by $T_\mathrm{c}$. Right: aniline and hexane, measured [@ict1928, page 397], by mass and not by mole fraction. Warm above the curve, one liquid; below it, two.
:::

::: example ex:mix-parting-temperature (A prediction from pressures)
For carbon disulfide and acetone the pressures at 35 °C gave $\Omega = \qty{4.09}{kJ/mol}$. At which temperature will these two liquids part?
$$ T_\mathrm{c} = \frac{\Omega}{2\,\const{R}} = \qty{246}{K}, $$
which is −27 °C.

*Compare.* The *International Critical Tables* give −39.5 °C, 234 K [@ict1928, page 397]. The prediction is 12 K too high. That is an error of 5 %, for a number that comes from a pressure gauge more than 70 K away and from a model with one constant. We assumed that $\Omega$ does not change with temperature and that the arch has no lean, and both are only roughly true.
:::

And oil and water? There $\Omega$ is far above $2RT$ at every temperature of a kitchen, so the edges of the region lie close to the two pure liquids. With $\Omega = 10\,RT$ only 5 molecules in 100,000 would be strangers. @fig:mix-oil-and-water shows one part of the reason: water molecules hold each other with hydrogen bonds, and a molecule of oil offers none. But do not trust the simple model here. The molecules differ in size, and the water around a molecule of oil arranges itself in a way of its own. For this pair $\Omega$ is a name for the answer and not an explanation. We come to a better one in P6.

::: figure fig:mix-oil-and-water {fig=p3-10-oil-and-water width=1}
Water among water, and water beside oil. Each molecule in the crowd on the left holds up to four others. At the edge of the oil some of its places stay empty.
:::

## The mixture that boils like one {#sec:mix-azeotrope}

One more thing is hidden in the pressures. Go back to @fig:mix-raoult-and-real. For carbon disulfide and acetone the total pressure climbs, reaches 655 mmHg near $x = 0.67$, and falls again. In the row with $x = 0.6713$ the vapour has $y = 0.669$ and 0.668 in two runs. Liquid and vapour have the same composition. Boil this mixture, and the vapour takes both substances in exactly the proportion in which they stand in the glass. Nothing gets richer. It boils away at one temperature, to the last drop, like a pure substance (@fig:mix-same-vapour-same-liquid). Such a mixture is an [azeotrope]{.idx}, from Greek words for "boils without change".

::: figure fig:mix-same-vapour-same-liquid {fig=p3-10-same-vapour-same-liquid width=1}
Vapour against liquid for two mixtures of 1900 [@zawidzki1900]. Where the curve crosses the diagonal, vapour and liquid are the same. This happens at the highest or the lowest pressure.
:::

Why does it come at the top of the pressure curve? Left of the top, one more drop of carbon disulfide raises the pressure. The substance that raises the pressure is the one that is richer in the vapour than in the liquid. Right of the top, acetone is that substance. At the top neither of them is, so $x = y$. @exr:mix-azeotrope makes a proof of this. For chloroform and acetone the pressure has a lowest point, 248 mmHg, somewhere between $x = 0.58$ and $0.66$, and there the same thing happens.

This sets a limit to boiling as a way to part liquids. In @fig:mix-richer-vapour each step brought you nearer to a pure liquid. Here the steps end at the azeotrope and cannot pass it.

::: check chk:friends-and-strangers
1. In @fig:mix-check-hump, at which of the three temperatures can the pair stand as two layers? Which temperature is the highest, if the pair follows @mod:mix-regular?
2. A pair has $\Omega = \qty{6.0}{kJ/mol}$. Will it mix in all proportions at 25 °C? At which temperature does the answer change?
3. A mixture of two liquids boils at one steady temperature from the first drop to the last. Name two different things that it can be, and one measurement that tells them apart.
:::

::: figure fig:mix-check-hump {fig=p3-10-check-hump width=0.8}
For the questions. $\Delta_\mathrm{mix}G_\mathrm{m}$ against the mole fraction for one pair of liquids at three temperatures, 1, 2 and 3.
:::
