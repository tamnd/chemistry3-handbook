---
title: Heat used twice
---

In Chapter 3 you boiled 1000 kg of juice down to 230.8 kg of syrup, and 769.2 kg of steam went up. That was the first book. Now open the second one, and look for the place where the money leaves.

## The evaporator with both books {#sec:enf-evaporator}

::: example ex:enf-evaporator (How much steam makes the syrup?)
*The question.* 1000 kg of juice come in with 80 °C each hour. They boil at 100 °C. The heat comes from fresh steam of 120 °C that turns into water in the jacket of the pan. How much fresh steam does the pan need?

*Known.* The juice has $c_p = 3.8$ kJ/(kg K). For the water that evaporates we take the latent heat from the table, 2256.5 kJ/kg at 100 °C. The numbers are our round numbers. (Real juice boils a little above 100 °C, because of the sugar.)

*Draw, line, basis.* The line goes round the juice and not round the jacket. The basis is one hour.

*First book.* 769.2 kg of steam and 230.8 kg of syrup, as before.

*Second book.* The way does not matter, so take an easy one: first warm all of the juice to 100 °C, then boil the water off.
$$ \qty{1000}{kg} \times \qty{3.8}{kJ/(kg.K)} \times \qty{20}{K} = \qty{76.0}{MJ} $$
$$ \qty{769.2}{kg} \times \qty{2256.5}{kJ/kg} = \qty{1735.7}{MJ} $$
Together the pan needs 1811.7 MJ.

*The fresh steam.* Each kilogram gives its latent heat at 120 °C, 2202.1 kJ:
$$ \frac{\qty{1811.7}{MJ}}{\qty{2.2021}{MJ/kg}} = \qty{822.7}{kg} . $$

*Look back.* 822.7 kg of fresh steam drive off 769.2 kg of water. That is 1.07 kg for each kilogram.
:::

Remember this number: *one pan needs a little more than one kilogram of steam for each kilogram of water*. It has to be like this. One kilogram turns into water on one side of the wall, and one kilogram turns into steam on the other side. The latent heats are nearly equal. The bit above 1 is for warming the juice.

::: figure fig:enf-evaporator-with-energy {fig=t1-08-evaporator-with-energy width=1}
The evaporator of @ex:enf-evaporator. Each stream has its kilograms and its megajoules, with zero for water and juice at 0 °C.
:::

::: figure fig:enf-evaporator-widths {fig=t1-08-evaporator-widths width=1}
The energy of the evaporator as bands. Nearly all that goes in leaves with the steam at the top. The syrup, for which all this is done, takes less than 3 percent with it.
:::

Now look at @fig:enf-evaporator-widths for a while. 1811.7 MJ come in through the wall and 304 MJ with the juice. 2058.1 MJ leave with the steam and 57.6 MJ with the syrup. So the energy is not used up at all! It is still there, in the steam that goes up, nearly to the last megajoule. That steam has 100 °C. In the old mills it went into the sky.

What would you do with it?

## One more pan {#sec:enf-second-pan}

You would like to boil something with it. For example more juice. But stop: can steam of 100 °C boil juice of 100 °C? The account has nothing against it. But heat only goes through a wall when one side is hotter than the other (@rem:enf-no-direction). With 100 °C on both sides nothing happens.

So the second pan has to boil at a *lower* temperature. How do you do that? The table has the answer: at 60 °C water boils when the pressure is 19.9 kPa, a fifth of the pressure of the air. The second pan is closed, and a pump keeps the pressure low.

::: figure fig:enf-why-the-second-boils-colder {fig=t1-08-why-the-second-boils-colder width=1}
The curve of the boiling water, with both pans on it. Between them lie 40 K. This step drives the heat through the wall of the second pan.
:::

::: example ex:enf-two-pans (The same syrup with two pans)
*The question.* The juice goes through a pan at 100 °C and then through a pan at 60 °C. The steam of the first pan heats the second one. How much fresh steam is needed now?

*Unknown* are the steam of the first pan, $m_1$, and that of the second pan, $m_2$, in kg for an hour.

*First book,* round both pans:
$$ m_1 + m_2 = \qty{769.2}{} . $$

*Second book,* round the juice in the second pan. The steam of the first pan turns into water there and gives $2256.5\,m_1$. The juice that comes over has $1000 - m_1$ kilograms, and it cools from 100 to 60 °C. This also gives heat, $3.8 \times 40 = 152$ kJ for each kilogram. (We keep 3.8 for the thicker juice, too. In truth it has a little less.) Both together boil off $m_2$ at 60 °C:
$$ \qty{2256.5}{}\,m_1 + 152\,(1000 - m_1) = \qty{2357.7}{}\,m_2 . $$

*Solve.* Put $m_2 = 769.2 - m_1$ into it:
$$ m_1 = \frac{\qty{2357.7}{} \times \qty{769.2}{} - 152 \times 1000}{\qty{2256.5}{} - 152 + \qty{2357.7}{}} = \qty{372.4}{kg} , \qquad m_2 = \qty{396.8}{kg} . $$

*The fresh steam* has to warm the juice to 100 °C and to boil off $m_1$:
$$ \frac{\qty{76.0}{MJ} + \qty{372.4}{kg} \times \qty{2.2565}{MJ/kg}}{\qty{2.2021}{MJ/kg}} = \qty{416.1}{kg} . $$

*Check* with the second book round the first pan: $76.0 + 840.3 = 916.3$ MJ are needed, and $416.1 \times 2.2021 = 916.3$ MJ come in.

*Answer.* 416 kg where it was 823 kg. That is 0.54 kg for each kilogram of water.
:::

::: figure fig:enf-one-pan-or-two {fig=t1-08-one-pan-or-two width=1 interactive=enf-one-pan-or-two}
One pan and two pans for the same syrup. The band of the fresh steam is about half as wide. In the moving version you add a third and a fourth pan.
:::

Why not a hundred pans? Go on with the same sum:

| Pans | Boiling at, °C | Fresh steam, kg | For one kilogram of water |
| ---: | --------------------- | ---: | ---: |
| 1 | 100 | 823 | 1.07 |
| 2 | 100, 60 | 416 | 0.54 |
| 3 | 100, 80, 60 | 280 | 0.36 |
| 4 | 100, 85, 70, 55 | 210 | 0.27 |

The second pan saves 407 kg, the third one 136 and the fourth one only 70. Each pan costs as much as the last one. And there is a second reason. Between the hottest and the coldest pan lie only some 40 K, and all pans have to share them. With many pans each wall has a small step, and a small step drives little heat. So each wall has to be larger. Where one stops is a question of money, and Chapter 12 answers it.

Is energy *saved* in the second pan? Be careful with the word. 1035 MJ still leave with the last steam, and it has 60 °C now. (That is $396.8 \times 2608.8$ kJ, counted from 0 °C as in @fig:enf-evaporator-widths.) The heat was used twice, once at 100 °C and once at 60 °C. Each time it came out a little colder on the other side. You can use heat again only as long as there is still a way downwards.

## The man who had the idea {#sec:enf-rillieux}

::: figure fig:enf-rillieux-drawing {fig=t1-08-rillieux-drawing width=1}
Before and after, drawn new from the idea. At the top the open kettles in a row over a fire: each one sends its steam into the sky. Below it the closed pans: each one sends its steam into the next.
:::

In Chapter 1 you met Norbert Rillieux. In 1843 and 1846 he had his patents for pans in a row [@inventrillieux2026; @parishesrillieux2026]. Now you can see how good the idea was. The open kettles over the fire needed fresh heat for each kilogram of water. Three closed pans need about a third of it, and our table shows why.

And the numbers are only one half of it. The boiling juice no longer had to be ladled by hand from kettle to kettle. The people who did this were enslaved, and it burned them. Chapter 1 has told what the machine changed for them and what it did not.

Today juice, milk, sea water and the lye of the paper mills go through pans in a row. Few ideas have saved more fuel.

## The way does not matter {#sec:enf-route}

Twice in this section we took an "easy way": first warm all of it, then boil. In a real pan both happen at once. Why may we do that?

::: figure fig:enf-route-does-not-matter {fig=t1-08-route-does-not-matter width=1}
From water of 20 °C to steam of 100 °C. One way warms first and boils at 100 °C. The other one boils at 20 °C under low pressure, and then warms the thin steam and presses it together. Both sums are 2592 kJ.
:::

Look at the two ways in @fig:enf-route-does-not-matter, for one kilogram. The first one warms the water to 100 °C and boils it there: $335.2 + 2256.5 = 2591.7$ kJ. The second one evaporates it at 20 °C, which takes 2453.5 kJ. Then the steam goes from the row for 20 °C to the row for 100 °C, and this takes $2675.6 - 2537.5 = 138.1$ kJ. Together 2591.6 kJ. The last digit differs only because the table is rounded.

This is no accident. The enthalpy belongs to the *state*. It does not remember how the water got there. So you may walk from the beginning to the end on any path that is easy to compute. You know this from Volume P2, where a sum of reactions did the same (@sec:hea-hess-law). In Chapter 9 both come together.

::: figure fig:enf-check-second-pan {fig=t1-08-check-second-pan width=1}
Check question. Somebody has built two pans in a row, and both are open at the top. The steam of the first one goes through the jacket of the second one. What happens in the second pan?
:::

::: check chk:enf-twice
1. Answer the question of @fig:enf-check-second-pan.
2. The juice comes in with 100 °C and not with 80 °C. How much fresh steam does one pan need then? What is the number for one kilogram of water?
3. In the first pan 372 kg of water are boiled off, and in the second one 397 kg, although less steam goes in there. Where does the rest come from?
4. A friend says: "The second pan makes energy out of nothing, because now half of the steam is enough." Answer with the bands of @fig:enf-one-pan-or-two.
:::
