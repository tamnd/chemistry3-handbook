---
title: Hydrogen iodide
---

HD was easy in one way: the well was the same on both sides. Now a true reaction, with old bonds that break and new ones that form. $\ce{H2 + I2 <=> 2 HI}$ is an old friend. P4 followed it forward and back (@ex:ste-iodide-forward-back). Now we ask only where it stops.

## Eleven bulbs of 1899 {#sec:keq-bulbs}

Max Bodenstein worked with closed bulbs of glass. Some held hydrogen iodide at the start, and others held the two elements. He kept them in a hot bath until nothing changed any more, and then he measured which part of the HI was split [@bodenstein1899]. His paper of 1899 has this share for eleven temperatures between 283 and 508 °C. Do not repeat it. These gases attack the eyes and the lungs, and hot closed glass with hydrogen in it can burst.

::: figure fig:keq-flask {fig=p6-07-hydrogen-iodide-flask width=1}
What the bulb holds at 427 °C, for 100 molecules at the start, all of them HI. Of them 78 are still HI. The others have become 11 $\ce{H2}$ and 11 $\ce{I2}$.
:::

At 427 °C a share of $x = 0.2157$ of the HI had fallen apart. From two molecules of HI come one $\ce{H2}$ and one $\ce{I2}$, so
$$ K = \frac{(1-x)^2}{(x/2)^2} = \frac{4\,(1-\qty{0.2157}{})^2}{\qty{0.2157}{}^2} = \qty{52.9}{}. $$ {#eq:keq-hi-measured}

## Five numbers for one bulb {#sec:keq-hi-parts}

::: example ex:keq-hydrogen-iodide (HI at 427 °C)
$T = \qty{700.15}{K}$. Take the short formulas for the turning first, $T/\theta_\mathrm{r}$ for HI and $T/(2\theta_\mathrm{r})$ for the two others.

*Mass.* $(127.91^2/(2.0157\times253.80))^{3/2} = 180.9$. The two HI have all the weight in both molecules. On the other side the $\ce{H2}$ has none of it.

*HI.* Turning $700.15/9.247 = 75.7$, shaking 1.010, together 76.5.

*$\ce{H2}$.* Turning $700.15/(2\times85.35) = 4.10$, shaking 1.000.

*$\ce{I2}$.* Turning $700.15/(2\times0.0537) = 6521$, shaking 2.818, together $1.838\times10^4$.

*Floor.* $\Delta E_0 = \qty{-8.15}{kJ/mol}$, and $\mathrm{e}^{8150/(8.3145\times700.15)} = 4.06$.

Together:
$$ K = \qty{180.9}{}\times\frac{\qty{76.5}{}^2}{\qty{4.10}{}\times\qty{1.838}{}\times10^4}\times\qty{4.06}{} = 57. $$
Bodenstein has 52.9.

*Look back.* Five numbers between 1 and 18,000 have to come together to hit a 53, and they miss it by 8 %. The mass and the $\ce{I2}$ could each spoil it by a factor of a hundred.
:::

::: figure fig:keq-hi-parts {fig=p6-07-hi-in-parts width=1}
The parts of $K$ for hydrogen iodide at 427 °C, as steps on a line of factors. Two large ones nearly cancel each other.
:::

One word on the $\ce{I2}$. It has a great many open turns, because it is heavy and long. That is why the starting side is not poor, although the masses speak for HI. A heavy molecule has many states wherever it is.

## Where does the gap come from? {#sec:keq-hand-or-full}

The short formula for $\ce{H2}$ is the weak one. Its steps are 171 K and more, and at 700 K that is not small. The sum over all levels with the weights 1/4 and 3/4 gives 4.27 and not 4.10. This one step brings 57 down to 54.7. With the small corrections for bonds that stretch and are no springs we get 54.4. That is 3 % above the measured number.

::: figure fig:keq-hand-full {fig=p6-07-hand-or-full width=1}
What each step of care does to $K$ at 427 °C: the short formulas, the full sum for $\ce{H2}$, and the full sums for all three. The broken line was measured.
:::

It is the lesson of @ex:keq-short-formula-too-far from the other side. There somebody forgot a motion that wakes up late. Here it is a motion that is awake, but not wide awake.

| °C | measured | short | full | full : measured |
| ---: | -----: | -----: | -----: | -----: |
| 283 | 84.5 | 96.4 | 91.7 | 1.09 |
| 328 | 74.1 | 79.9 | 76.1 | 1.03 |
| 356 | 68.5 | 71.9 | 68.6 | 1.00 |
| 393 | 59.6 | 63.4 | 60.5 | 1.02 |
| 427 | 52.9 | 56.9 | 54.4 | 1.03 |
| 443 | 50.4 | 54.3 | 51.9 | 1.03 |
| 508 | 39.8 | 45.6 | 43.7 | 1.10 |

Table: Seven of the eleven temperatures. Measured: from the shares in [@bodenstein1899]. The two other columns are ours.

::: figure fig:keq-bodenstein {fig=p6-07-hi-against-bodenstein width=1}
All eleven constants of 1899 and our two computed lines.
:::

The full sums stay within 10 % at all temperatures, and within 4 % between 302 and 443 °C. At both ends the measured numbers are lower than ours by 7 to 10 %. A fault of the floor cannot do this. It moves all points to the same side, the cold ones a little more than the hot ones. Here both ends miss, and the middle does not. So the ends have to do with something else. For the coldest bulbs Bodenstein himself had doubts about the temperature and about the iodine (@lab:ste-the-iodide-of-1899). For the hottest ones we do not know.

## An honest word about the floor {#sec:keq-hi-honest}

Where do the 8.15 kJ/mol come from? We took them from a table of heats [@cox1989]: $2\times(26.50 - 8.66) - (0 - 8.47) - (62.42 - 10.12)$ kJ/mol. Each bracket is a heat of formation at 298 K less the heat on the way up from 0 K. The book of the spectra does not help here. It says that its energy for breaking HI was itself computed with a heat of formation [@huberherzberg2026].

So this constant is not all from light. Masses, turning and shaking are, but the floor came out of a vessel. The table of heats gives $\pm0.10$ kJ/mol for HI. For two HI that is 0.2, and at 427 °C it moves $K$ by 3.5 %. We did not find out how that heat was measured. If a constant like Bodenstein's was part of it, our test would be weaker than it looks.

::: check chk:keq-largest-factor
@fig:keq-check-factor lists the five parts of the bulb, each with the share by which it may be wrong. A friend finds $K = 80$ at 427 °C. Which part would you check first, and which part last?
:::

::: figure fig:keq-check-factor {fig=p6-07-check-the-largest-factor width=1}
The five parts of $K$ for hydrogen iodide at 427 °C, and what can go wrong in each.
:::
