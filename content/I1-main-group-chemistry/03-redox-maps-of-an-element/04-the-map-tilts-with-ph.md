---
title: The map tilts with pH
---

Nearly every arrow on Latimer's line needs $\ce{H+}$. If you take the $\ce{H+}$ away, these steps get harder. The one that needs none stays as it was. So one element has as many maps as there are pH values, and two of them are in the tables: pH 0 and pH 14.

## Two maps of one element {#sec:fro-two-maps}

::: figure fig:fro-two-maps {fig=i1-03-acid-and-base-maps width=1 interactive=tilt-the-map}
Chlorine at pH 0 and at pH 14. The three points on the left are drawn once more in a larger frame. On the site you slide the pH from 0 to 14.
:::

In @fig:fro-two-maps the whole right side has come down. How far? Look at one step with its hydrogen:
$$ \ce{HClO + H+ + e- -> 1/2 Cl2 + H2O}. $$
Each $\ce{H+}$ that a step needs for one electron takes 0.059 V off the potential for each unit of pH. This is the Nernst equation of P2 (@eq:ele-nernst). $\ce{HClO}$ needs one. Above pH 7.55 the species is $\ce{ClO-}$, it needs two, and the potential falls twice as fast. At pH 14 there are 0.420 V left of the 1.630.

The step from $\ce{Cl2}$ to $\ce{Cl-}$ has no $\ce{H+}$ in it, so it stays at 1.360 V. Now compare the two steps on both sides of $\ce{Cl2}$:

| | left of $\ce{Cl2}$ | right of $\ce{Cl2}$ | $\ce{Cl2}$ is |
| --- | --: | --: | --- |
| pH 0 | 1.360 V | 1.630 V | in a valley |
| pH 14 | 1.360 V | 0.420 V | on a hill |

::: example ex:fro-chlorine-in-base (Chlorine in a basic solution)
At pH 14 one chlorine atom goes down to $\ce{Cl-}$ and gives 1.360 V. The other one goes up to $\ce{ClO-}$, and this costs 0.420 V:
$$ \ce{Cl2 + 2 OH- -> Cl- + ClO- + H2O} \qquad E^\circ = \qty{1.360}{} - \qty{0.420}{} = \qty{0.940}{V}. $$
One electron passes from atom to atom. With @eq:ele-log-k
$$ \log K = \frac{\qty{0.940}{}}{\qty{0.05916}{}} = \qty{15.9}{}, \qquad K = \qty{8e15}{}. $$
Start with the dissolved gas in place of the gas at 1 bar, and it is $\qty{1.3e17}{}$. Either way, no chlorine is left that anybody could find.
:::

That is the answer to the second half of your prediction. In clean water a part of the chlorine turns. In a base all of it does. With acid the map tilts back, and the point in the middle becomes a valley: at pH 0 the same reaction has $1.360 - 1.630 = \qty{-0.270}{V}$, so it runs the other way.

## Acid or ion? {#sec:fro-acid-or-ion}

Between the two maps lies the water that people drink and swim in. There the step at +1 has two species at once, the acid and its ion:
$$ \ce{HClO <=> H+ + ClO-}. $$

::: example ex:fro-half-and-half (The pH where both are equal)
<!-- chb:allow N007 the energies are printed in this block, from the table that it cites; the volume names no table of its own -->
The Gibbs energies of formation are −79.9 kJ/mol for $\ce{HClO}$ and −36.8 for $\ce{ClO-}$ [@wagman1982]. So $\Delta G^\circ = \qty{43.1}{kJ/mol}$. One unit of pH is worth $RT\ln 10 = \qty{5.708}{kJ/mol}$, and
$$ \mathrm{p}K_\mathrm{a} = \frac{\qty{43.1}{}}{\qty{5.708}{}} = \qty{7.55}{}. $$
At pH 7.55 there is as much acid as ion. For any other pH, the share of the acid is
$$ \frac{1}{1 + 10^{\,\mathrm{pH} - \qty{7.55}{}}}. $$ {#eq:fro-share-hclo}
At pH 6 this is 97 percent, at pH 9 it is 3 percent.
:::

::: figure fig:fro-hypochlorite-share {fig=i1-03-hypochlorite-share width=0.95}
The shares of hypochlorous acid and of its ion against the pH, computed with @eq:fro-share-hclo.
:::

Is this only bookkeeping? No. The small neutral acid disinfects better than the ion. That is why waterworks add chlorine at a pH where @fig:fro-hypochlorite-share still has much of the acid, and why the advice is to stay below pH 8 [@dwichlorine2026]. Using this is work for a waterworks, which sets the pH of a thin solution and measures it. At home nobody adds an acid to bleach to make it stronger. That is how chlorine gets into a room (@pit:fro-never-mix).

A pool has its window for the same reason. The rules of California ask for a pH between 7.2 and 7.8 [@wilken2017]. @fig:fro-pool puts this window on the curve. At its lower end 69 percent is acid, at its upper end 36 percent. Farther up, less and less of the chlorine is the acid. The lower end must have other reasons, for there the share of the acid is larger. The report does not name them.

::: figure fig:fro-pool {fig=i1-03-swimming-pool-window width=0.95}
The window for the pH of a public pool in California, on the curve of hypochlorous acid. The window is a rule, the curve is computed. How strong the water is at killing germs is not on the axis.
:::

## What the label is about {#sec:fro-label}

Bleach is sold basic. Now you know why. In base the hypochlorite has no way back to chlorine, for that way needs $\ce{H+}$. The base keeps the bottle quiet.

An acid takes away this protection. It brings the $\ce{H+}$ that @eq:fro-chlorine-water needs to run backwards:
$$ \ce{HClO + H+ + Cl- -> Cl2 + H2O}. $$
All that is missing is chloride. Bleach has it from the start, because each atom that went up in the factory sent another one down (@ex:fro-chlorine-in-base). And one thing makes it worse than any number on the map. Chlorine is a gas. It leaves the liquid for the air of the room, so the balance does not settle, and more follows.

::: figure fig:fro-label {fig=i1-03-why-the-label-warns width=1}
The one reaction behind the warning, and what stands on its two sides. Never mix. It is a drawing of a danger and not of an experiment.
:::

::: pitfall pit:fro-never-mix (No experiment)
**Never test this.** Chlorine attacks the eyes and the lungs, and no window makes it safe at home. Bleach meets no other product, and that includes vinegar, descaler, toilet cleaner and everything with ammonia. One product at a time, from its own bottle, and rinsed away before the next one (@pit:lau-one-bleach). If the air in a room gets bad, go out at once and take the others with you. Then call the poison centre or the emergency number from outside.
:::

People who worked with these products every day were hurt too. In a restaurant in New Jersey somebody opened the dishwasher, and fumes came out. A product against limescale and a bleach had met in the machine. The worker had asthma, and died [@njbleach2026].

::: figure fig:fro-accident {fig=i1-03-accident-in-a-kitchen width=1}
Two accidents from two reports, step by step [@njbleach2026; @wilken2017]. Neither report says that anybody wanted to mix anything.
:::

The second story of @fig:fro-accident is from a public pool in California, in June 2015. Two pumps feed such a pool, one with hypochlorite and one with acid, and the running water keeps the two far apart. One night the water stopped. By a fault the two feeds did not. When the main pump started again in the afternoon, chlorine gas came into a pool with about 50 people in it. Of these, 34 became ill, and 17 went to a hospital [@wilken2017].

::: misconception mis:fro-two-cleaners (Two cleaners clean better than one)
*"Bleach is strong and descaler is strong, so both together are stronger."* We found no study that counts how many people think so. But the accidents happen, and the first rule of a poison centre for the spring cleaning is the opposite: never mix cleaning products [@poisoncontrolcleaning2026].

Ask the map. Bleach cleans because of hypochlorite. The acid turns it into a gas that leaves. The descaler works because of its $\ce{H+}$, and the reaction uses it up. So both lose what they are bought for, and the room gets what nobody wants to breathe (@sec:fro-label).
:::

::: figure fig:fro-label-and-map {fig=i1-03-check-label-and-map width=1}
For the check: three labels with invented names. The words are of the kind that you find in a shop.
:::

::: check chk:the-map-tilts-with-ph
1. Which pair of bottles in @fig:fro-label-and-map has its reason on the map of chlorine? May the bottles of the other pairs meet?
2. Compute the share of $\ce{HClO}$ at pH 8.0.
3. The step from $\ce{Cl2}$ to $\ce{Cl-}$ has the same potential in acid and in base. Which other step on the map of chlorine keeps its potential? Look for one without $\ce{H+}$, or show that there is none.
4. Somebody says: "Bleach is dangerous because it is unstable." What would you ask back?
:::

The map has explained a warning, and the explanation was good. This is the moment to be careful with it. A map that is right about bleach is easily believed about everything else.
