---
title: Ammonia with ideal gases
---

We have $K = 4.90 \times 10^{-5}$ for 450 °C. It came from a table, and no tube was involved. Now we want the share of ammonia at 100 atmospheres. In Chapter 12 a program searched for the lowest point. Here we can do better, because Larson and Dodge chose their gas well: about three parts of hydrogen to one of nitrogen.

## One equation, one root {#sec:sqz-one-equation}

If the gas starts with one part of $\ce{N2}$ and three parts of $\ce{H2}$, the two keep this ratio for ever. Each step of the reaction takes them away as 1 to 3. So one unknown is enough. We take the mole fraction $y$ of ammonia.

::: derivation der:sqz-one-equation (The ammonia equation) {lean="none: algebra with one square root; the check is to put the root back"}
*Line 1.* The rest of the gas, $1-y$, is a quarter nitrogen and three quarters hydrogen:
$$ x(\ce{N2}) = \tfrac14(1-y), \qquad x(\ce{H2}) = \tfrac34(1-y). $$

*Line 2.* Put this into $Q_x$ of @eq:sqz-pressure:
$$ Q_x = \frac{y^2}{\tfrac14(1-y)\cdot\left(\tfrac34\right)^3(1-y)^3} = \frac{256}{27}\,\frac{y^2}{(1-y)^4}. $$

*Line 3.* At balance the activities of the three gases give $K$. For a real gas the activity is $\phi_\mathrm{B}\,x_\mathrm{B}\,p/p^\circ$ (Chapter 8). We carry the three factors along in one symbol, so that we need not do this twice:
$$ K = Q_x\left(\frac{p}{p^\circ}\right)^{-2} K_\phi, \qquad K_\phi = \frac{\phi(\ce{NH3})^2}{\phi(\ce{N2})\,\phi(\ce{H2})^3}. $$ {#eq:sqz-k-phi}
For ideal gases $K_\phi = 1$.

*Line 4.* Both sides are squares. Take the root:
$$ \frac{y}{(1-y)^2} = q, \qquad q = \frac{\sqrt{27}}{16}\,\frac{p}{p^\circ}\sqrt{\frac{K}{K_\phi}}. $$ {#eq:sqz-one-equation}

*Line 5.* This is a quadratic equation in $y$, and only one of its roots lies between 0 and 1:
$$ y = \frac{1 + 2q - \sqrt{1+4q}}{2q}. $$ {#eq:sqz-root}
:::

Everything that somebody can do to this mixture stands in $q$. Squeeze it, and $q$ grows in step with $p$. Heat it, and $q$ falls with the root of $K$. How the left side turns $q$ into a share you can see in @fig:sqz-one-equation-one-root. It starts at zero, climbs without end, and never turns back. So for each pressure there is one answer, and no more than one.

::: figure fig:sqz-one-equation-one-root {fig=p3-13-one-equation-one-root width=1}
The two sides of the ammonia equation at 450 °C. The curve belongs to the mixture, each level line to a pressure. They cross once.
:::

## From three tables to 16.2 {#sec:sqz-three-tables}

::: example ex:sqz-ideal (Ammonia at 450 °C and 100 atmospheres)
The system is a mixture of nitrogen, hydrogen and ammonia, made from one part of $\ce{N2}$ and three of $\ce{H2}$. It is in balance at 450 °C and 100 atm, which is 101.325 bar. We treat it as ideal, so $K_\phi = 1$. With $K = 4.90 \times 10^{-5}$ the root of $K$ is $7.00 \times 10^{-3}$, and
$$ q = \qty{0.3248}{} \times \qty{101.325}{} \times \qty{7.00}{} \times 10^{-3} = \qty{0.230}{}. $$
$$ y = \frac{1 + \qty{0.461}{} - \sqrt{\qty{1.921}{}}}{\qty{0.461}{}} = \frac{\qty{0.0746}{}}{\qty{0.461}{}} = \qty{0.162}{}. $$
The calculation gives 16.2 percent of ammonia. Larson and Dodge found 16.35.

*Second way.* Put the root back. The shares are 0.162, 0.2095 and 0.6286, so the partial pressures are 16.4 bar for ammonia, 21.2 for nitrogen and 63.7 for hydrogen. Then $16.40^2/(21.23 \times 63.70^3) = 4.90 \times 10^{-5}$.
:::

Stop here for a moment. Heats came from calorimeters, entropies from heat capacities and from the light of the molecules. Somebody warmed the pure gases and wrote down how much heat they took. The heat that we used does not come from this mixture. And the sum misses the gas of 1923 by a fifth of a percentage point. @fig:sqz-road-to-ideal has the road on one page.

::: figure fig:sqz-road-to-ideal {fig=p3-13-road-to-ideal width=1}
Five steps from the tables to the mixture. The first four know nothing of nitrogen and hydrogen at 100 atmospheres.
:::

It is a good moment to be proud. It is also a good moment to be careful, because *one* hit can be luck. We shall ask the other 27 points.

## A map {#sec:sqz-map}

With @eq:sqz-root you can draw the whole country (@fig:sqz-map-of-ammonia). Each line needs one $K$, and each point on it one square root.

::: figure fig:sqz-map-of-ammonia {fig=p3-13-map-of-ammonia width=1}
Ammonia at balance for six temperatures, ideal gases, one part of $\ce{N2}$ to three of $\ce{H2}$. The cross is the point of 1923 that opened this chapter.
:::

Three things are worth a look.

*At low pressure the lines start straight.* There $y$ is small, the left side of @eq:sqz-one-equation is nearly $y$, and so $y \approx q$. Double the pressure and you double the ammonia. At 10 atmospheres and 450 °C, $q$ is 0.0230 and $y$ is 0.0220.

*At high pressure they bend.* From 200 to 300 atmospheres the pressure grows by half, and the share at 450 °C goes from 25.5 to 32.0, a quarter more. The first atmospheres are the cheap ones. To reach 50 percent at this temperature an ideal gas would need nearly 870 atmospheres.

*Cold beats pressure.* At 300 °C and 100 atmospheres you would have 51.6 percent. At 450 °C not even 300 atmospheres bring you there.

## The best mixture {#sec:sqz-feed}

Is one to three the best feed? Hold $y$ fixed in your mind. The rest of the gas is $1-y$, and we may share it out between nitrogen and hydrogen. The quotient has $x(\ce{N2})\,x(\ce{H2})^3$ below the line. The larger this product, the smaller the constant that is enough for the same $y$. A product of the form $x\,z^3$ with a fixed sum is largest at $z = 3x$. So *for ideal gases the highest share of ammonia comes with one to three*, at each pressure and each temperature (@fig:sqz-mixture-of-the-feed).

::: figure fig:sqz-mixture-of-the-feed {fig=p3-13-mixture-of-the-feed width=1}
The share of ammonia at 450 °C and 100 atmospheres against the hydrogen for one nitrogen in the feed. The top is flat: with two to one or four to one you lose less than one percentage point.
:::

In @sec:sqz-nitrogen the most ammonia came with equal amounts of nitrogen and hydrogen. Is that a contradiction? No, it was another question. There the hydrogen was fixed, and we counted *moles* of ammonia. Here we ask for the *share*. When hydrogen is dear and nitrogen is cheap, the first question is the better one. But then more gas must be pressed together and heated for each tonne. Before you look for "the best" mixture, say best for what.

## Why nobody works at 300 °C {#sec:sqz-cold}

The map says: go to the cold. Volume P2 told you the other half (@sec:far-warm-fast, @fig:far-haber-loop). A mixture reaches its balance only if it has time, and in the cold it takes too long. The catalyst makes it faster, but only where the catalyst itself is warm enough.

@fig:sqz-cold-would-be-better puts the two together. The balance line falls with the temperature. The line of the speed rises. We invented the second one, with a simple rule: fifty degrees less make the reaction ten times slower. What comes out of the tube is the product of the two, and it has a top. A better catalyst moves this top to the cold. It cannot lift the balance line by a hair, since a catalyst has no place in $\Delta G^\circ$.

::: figure fig:sqz-cold-would-be-better {fig=p3-13-cold-would-be-better width=1}
Balance and speed at 100 atmospheres. The balance is computed. The share of it that is reached in a given time follows an invented rule. The lowest curve is what leaves the tube.
:::

So a real plant makes peace. The tube is as cold as the catalyst allows, and the pressure repairs a part of what the heat has spoiled. The Environmental Protection Agency of the United States names 138 to 345 bar for the loops of ammonia works [@epa1995]. In @lab:sqz-ten-factories you can be the manager of ten such plants, on paper.

::: check chk:ammonia-ideal
1. @fig:sqz-check-read-the-map shows the share of ammonia against the temperature at 10, 100 and 300 atmospheres. Which letter belongs to which pressure?
2. A works at 100 atmospheres wants 25 percent at balance. Which temperature does it need? And at 300 atmospheres?
3. At 450 °C somebody goes from 10 to 20 atmospheres and nearly doubles the share. Somebody else goes from 300 to 600 and hopes for the same. What does @eq:sqz-one-equation say?
4. A new catalyst works at 100 degrees less than the old one. Which line of @fig:sqz-cold-would-be-better moves, and what does it do to the ammonia at balance at 450 °C?
:::

::: figure fig:sqz-check-read-the-map {fig=p3-13-check-read-the-map width=1}
For questions 1 and 2. Three pressures without their names.
:::
