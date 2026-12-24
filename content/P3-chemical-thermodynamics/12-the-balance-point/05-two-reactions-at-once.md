---
title: Two reactions at once
---

When steam blows over glowing coal, a gas comes out that burns. Whole towns were once lit with such a gas. Two things happen in the bed of coal:
$$ \ce{C(s) + H2O(g) <=> CO(g) + H2(g)}, $$ {#eq:ext-steam-carbon}
$$ \ce{CO(g) + H2O(g) <=> CO2(g) + H2(g)}. $$ {#eq:ext-shift-again}
The second one is our old friend. It uses the $\ce{CO}$ that the first one makes, and both use the same steam. Which of them do you compute first?

Neither. If you solve the first, the second spoils its balance. If you then solve the second, the first is off again. We need the lowest point of one surface with two directions.

## A map in place of a road {#sec:ext-two-reactions}

Give each reaction its own extent, $\xi_1$ and $\xi_2$. A mixture is now a point on a map, and $G_\mathrm{sys}$ is the height of the land above it.

::: derivation der:ext-two-slopes (Two reactions, two slopes, one lowest point)
The system is closed, at constant temperature and pressure. Two reactions can run in it.

*Step 1.* Each amount changes by both reactions, and the changes add:
$$ \mathrm{d}n_\mathrm{B} = \nu_{\mathrm{B},1}\,\mathrm{d}\xi_1 + \nu_{\mathrm{B},2}\,\mathrm{d}\xi_2. $$

*Step 2.* Put this into $\mathrm{d}G_\mathrm{sys} = \sum\mu_\mathrm{B}\,\mathrm{d}n_\mathrm{B}$, and sort by the two extents. In front of each stands the sum that we know from @eq:ext-slope:
$$ \mathrm{d}G_\mathrm{sys} = \Delta G_1\,\mathrm{d}\xi_1 + \Delta G_2\,\mathrm{d}\xi_2. $$ {#eq:ext-two-slopes}

*Step 3.* The two extents can change independently of each other. If $\Delta G_1$ were not zero, a small step in $\xi_1$ with $\mathrm{d}\xi_2 = 0$ would lower $G_\mathrm{sys}$ in one of the two directions. The same holds for $\Delta G_2$. So at the lowest point *both* are zero.

*Step 4.* For each of them the four lines of @der:ext-k-from-g hold without a change. Therefore $Q_1 = K_1$ and $Q_2 = K_2$ in one and the same mixture.
:::

::: lean der:ext-two-slopes
**A computer checked this.** The derivation shows that all slopes are zero at the lowest point. Lean checked the other direction, and not this one. Any number of ideal gases may stand over any number of pure solids, and any number of reactions may run. If all slopes are zero in one mixture, and no gas is missing in it, every other gas that the reactions can make lies higher, so there is no second lowest point. One thing went in: each molecule of the gas has at least one atom that never goes into a solid. Over carbon these are the atoms of H and O. Lean did not check that a point with all slopes zero exists.
:::

@fig:ext-two-valleys-at-once is the map of this land for steam over hot carbon.

::: figure fig:ext-two-valleys-at-once {fig=p3-12-two-valleys-at-once width=1 interactive=two-valleys-at-once}
The Gibbs energy of one mole of steam over carbon at 1 bar, as a map with lines of equal height. To the right more carbon reacts, and upwards more $\ce{CO}$ goes on to $\ce{CO2}$. There is one lowest point.
:::

The land is a single bowl. The reason is that of @sec:ext-one-minimum: each mixing term bends upwards, and a sum of such terms does too.

## The gas from the coal {#sec:ext-steam-on-carbon}

::: example ex:ext-steam-on-carbon (Steam on hot carbon at 1000 K)
The system is one mole of steam with more than enough carbon, at 1000 K and 1 bar. Only the two reactions above can run. What is in the gas at balance?

The JANAF tables give [@janaf1998]
<!-- chb:allow N006 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
$$ \Delta G^\circ_1 = -\qty{200.275}{} + \qty{192.590}{} = \qty{-7.685}{kJ/mol}, \qquad K_1 = \mathrm{e}^{\qty{7.685}{}/\qty{8.314}{}} = \qty{2.520}{}, $$
<!-- chb:allow N007 the values are those of the JANAF tables at 1000 K, printed in the chapter -->
$$ \Delta G^\circ_2 = \qty{-3.021}{kJ/mol}, \qquad K_2 = \qty{1.438}{}. $$
Carbon is a pure solid and counts as 1.

*Four unknown pressures need four equations.* Two are the constants, with all pressures in bar:
$$ \frac{p(\ce{CO})\,p(\ce{H2})}{p(\ce{H2O})} = \qty{2.520}{}, \qquad \frac{p(\ce{CO2})\,p(\ce{H2})}{p(\ce{CO})\,p(\ce{H2O})} = \qty{1.438}{}. $$
The third is the account of the atoms. All hydrogen and oxygen came in as steam, with one O for each two H. In the gas as a whole this must still be so:
$$ p(\ce{H2O}) + p(\ce{H2}) = p(\ce{H2O}) + p(\ce{CO}) + 2p(\ce{CO2}), \quad\text{so}\quad p(\ce{H2}) = p(\ce{CO}) + 2p(\ce{CO2}). $$
The fourth is the sum, 1 bar.

*One unknown will do.* Take the ratio $r = p(\ce{H2O})/p(\ce{H2})$. The first constant gives $p(\ce{CO}) = 2.520\,r$. The second gives $p(\ce{CO2}) = 1.438\,r\,p(\ce{CO}) = 3.624\,r^2$. The atoms give $p(\ce{H2}) = 2.520\,r + 7.248\,r^2$, and then $p(\ce{H2O}) = r\,p(\ce{H2})$. So we guess $r$ and look at the sum.

| $r$ | $p(\ce{H2})$ | $p(\ce{CO})$ | $p(\ce{CO2})$ | $p(\ce{H2O})$ | sum |
| ------ | ------ | ------ | ------ | ------ | ------ |
| 0.1400 | 0.4949 | 0.3528 | 0.0710 | 0.0693 | 0.9880 |
| 0.1500 | 0.5411 | 0.3780 | 0.0815 | 0.0812 | 1.0818 |
| 0.1413 | 0.5008 | 0.3561 | 0.0724 | 0.0708 | 1.0000 |

The gas is 50 percent hydrogen, 36 percent $\ce{CO}$, 7 percent $\ce{CO2}$ and 7 percent steam.

*Second way.* Subtract the second equation from the first. This gives a third reaction, $\ce{C(s) + CO2(g) <=> 2CO(g)}$. Its Gibbs energy is $-7.685 + 3.021 = \qty{-4.664}{kJ/mol}$, and $K_3 = \mathrm{e}^{4.664/8.314} = 1.752$. We never used it. In our mixture $p(\ce{CO})^2/p(\ce{CO2}) = 0.3561^2/0.0724 = 1.75$. It is in balance by itself.
:::

We left something out. With carbon and hydrogen in one vessel, methane can form too: $\ce{C + 2H2 <=> CH4}$. At 1000 K the tables have +19.492 kJ/mol for it, so $K = 0.096$. With our hydrogen it comes to about 2 percent methane. That is small, and we may leave it out at 1000 K. At 700 K it would be a mistake. A program finds only the substances that you tell it about.

The same sum at each temperature gives @fig:ext-steam-on-carbon.

::: figure fig:ext-steam-on-carbon {fig=p3-12-steam-on-carbon width=1}
The gas over hot carbon from one mole of steam at 1 bar, without methane. At 600 K most of the steam is still there. Above 1200 K nearly all of it has become $\ce{CO}$ and hydrogen. Computed from the JANAF tables.
:::

The share of $\ce{CO2}$ goes up first and then down. No single reaction could do this. At 800 K the second reaction takes most of the $\ce{CO}$. Hotter, the first and the third win, and $\ce{CO2}$ goes back over the coal to $\ce{CO}$.

$\ce{CO}$ has no colour and no smell, and it kills. A gas like this belongs in a works with alarms, and charcoal never burns in a house, a garage or a tent.

## How many reactions are free? {#sec:ext-count}

We had three equations and used two. How do you know the number beforehand? Count what the atoms leave open. The vessel has five substances: C, $\ce{H2O}$, $\ce{CO}$, $\ce{CO2}$ and $\ce{H2}$. Five amounts can change. But three elements keep their atoms, and each of them takes one freedom away. That leaves $5 - 3 = 2$.

@fig:ext-count-independent does this count for four vessels.

::: figure fig:ext-count-independent {fig=p3-12-count-independent width=1}
How many reactions are independent: the number of substances minus the number of elements. Four vessels.
:::

The rule fails when two elements always travel together. In our gas cylinder with $\ce{CO}$, $\ce{H2O}$, $\ce{CO2}$ and $\ce{H2}$ there are $4 - 3 = 1$, and that is right. In a flask with $\ce{N2O4}$ and $\ce{NO2}$ the rule says $2 - 2 = 0$, although one reaction runs. Nitrogen and oxygen always come as one to two there, so the two accounts are one, and $2 - 1 = 1$.

It does not matter *which* two of the three you take. Each pair spans the same map, and the lowest point stays where it is.

## One price for each element {#sec:ext-element-prices}

With thirty substances nobody writes reactions. There is a shorter way to say what balance is. At the lowest point of @ex:ext-steam-on-carbon compute the price of hydrogen gas and split it into two halves:
$$ \mu_\mathrm{H} = \tfrac{1}{2}\,\mu(\ce{H2}) = \tfrac{1}{2} \times \qty{8.314}{}\,\ln \qty{0.5008}{} = \qty{-2.875}{kJ/mol}. $$
Carbon is a pure element, so $\mu_\mathrm{C} = 0$. From $\ce{CO}$ we get the price of oxygen atoms:
$$ \mu_\mathrm{O} = \mu(\ce{CO}) - \mu_\mathrm{C} = -\qty{200.275}{} + \qty{8.314}{}\,\ln \qty{0.3561}{} = \qty{-208.86}{kJ/mol}. $$
Now *predict* the price of $\ce{CO2}$: twice that of oxygen, −417.72. And from the table? $-395.886 + 8.314\,\ln 0.0724 = -417.72$. Steam should cost $2 \times (-2.875) - 208.86 = -214.61$, and it has $-192.590 + 8.314\,\ln 0.0708 = -214.61$.

So in balance each element has one price, and each molecule costs the sum of its atoms. If one molecule cost more than its atoms do elsewhere, it would pay to take it apart and to build something else.

That is how a program works (@fig:ext-how-a-program-does-it). You give it the temperature, the pressure, the atoms and a list of substances with their $\mu^\circ$. It starts with some mixture that has the right atoms. Then it goes downhill in $G_\mathrm{sys}$ and never loses an atom. It ends when all molecules agree about the prices of the elements. Nobody told it a single reaction. In an ideal gas there is one bowl, so it cannot stop in a wrong one. With solutions that are not ideal there may be more than one, and then the start matters.

::: figure fig:ext-how-a-program-does-it {fig=p3-12-how-a-program-does-it width=1}
The lowest point without any reaction. The zigzag is the simplest walk for the steam on carbon: first along one extent, then along the other. A good program takes a shorter way.
:::

::: check chk:two-reactions
1. @fig:ext-check-two-reactions shows a map with lines of equal height and four points. At which point are both reactions in balance? At which one is only the first in balance?
2. A gas holds $\ce{SO2}$, $\ce{SO3}$ and $\ce{O2}$. How many independent reactions are there?
3. In the gas of @ex:ext-steam-on-carbon somebody adds more carbon. What changes?
4. You compute a flame with the substances $\ce{CO2}$, $\ce{H2O}$, $\ce{N2}$ and $\ce{O2}$ and find no poisonous gas in it. What is wrong with this comfort?
:::

::: figure fig:ext-check-two-reactions {fig=p3-12-check-two-reactions width=0.85}
For question 1. Lines of equal height of $G_\mathrm{sys}$ over the extents of two reactions, with four points.
:::
