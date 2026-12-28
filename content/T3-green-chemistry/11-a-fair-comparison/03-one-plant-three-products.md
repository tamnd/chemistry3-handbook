---
title: One Plant, Three Products
---

A cow gives milk and meat. A refinery gives petrol, diesel and tar. Who asks for the footprint of the *milk* has to cut a cow into two parts, and the cow does not say where. Many comparisons are won or lost at this cut, long before anybody computes.

## Salt, water and current {#sec:fpr-three-products}

There is a plant where the cut is harder to find. Salt and water go in, and electric current. Three products come out, and all three are sold: chlorine, sodium hydroxide and hydrogen. You cannot get one of them without the others. How such a plant works belongs to volume T4. Here we need only its account.

::: figure fig:fpr-three-products {fig=t3-11-three-products-one-current width=1}
One arrow of current goes in, and three products come out. The masses belong to one kilogram of chlorine.
:::

The masses follow from the atoms. Two units of salt and two molecules of water hold what is needed for one molecule of chlorine, two units of sodium hydroxide and one molecule of hydrogen. In grams this is 70.9 to 80.0 to 2.02. So 1 kg of chlorine always comes with 1.13 kg of sodium hydroxide and 0.028 kg of hydrogen.

The current is the large item. The association of the makers in Europe gives 2.4 kWh for one kilogram of chlorine, and 0.3 kWh more for the pumps and the rest [@eurochlor2022]. We take 2.5 kWh as a round number. How much of it belongs to the chlorine?

## Three ways to share {#sec:fpr-three-ways}

::: definition def:fpr-allocation (Allocation) {lean="none: a definition, with nothing to prove"}
One process has several products and one common burden $B$. **Allocation** divides $B$ between the products by a rule. The rule gives each product $i$ a weight $w_i$, and its share is

$$ x_i = \frac{w_i}{\sum_j w_j}. $$ {#eq:fpr-share}

The shares add up to 1, so that nothing is lost and nothing is counted twice.
:::

What can be the weight? Three things are in common use.

- *By mass.* $w_i$ is the kilograms of each product. A scale can check it, and it does not change from year to year.
- *By money.* $w_i$ is what each product brings: its mass times its price. The thought behind it: the plant runs because somebody pays, so whoever pays more has caused more.
- *By moles.* $w_i$ is the amount of each product in moles. This stays near to what happens in the plant, because the current does its work particle by particle.

::: example ex:fpr-salt-and-current (Who carries 2.5 kilowatt hours?)
Share the 2.5 kWh for one kilogram of chlorine in the three ways. For the years 2010 to 2020 the makers give mean prices for one tonne: chlorine 165 euros, sodium hydroxide 224, hydrogen 1642 [@eurochlor2022].

| | Chlorine | Sodium hydroxide | Hydrogen |
| ------------------------------------ | ---: | ---: | ---: |
| mass, kg | 1.000 | 1.128 | 0.0284 |
| value, cents | 16.5 | 25.3 | 4.7 |
| moles, as a ratio | 1 | 2 | 1 |
| share by mass, percent | 46 | 52 | 1 |
| share by money, percent | 36 | 54 | 10 |
| share by moles, percent | 25 | 50 | 25 |
| kWh for 1 kg, by mass | 1.16 | 1.16 | 1.16 |
| kWh for 1 kg, by money | 0.89 | 1.21 | 8.84 |
| kWh for 1 kg, by moles | 0.62 | 1.11 | 22.0 |

*One entry in full.* By money, the sum is $16.5 + 25.3 + 4.7 = 46.4$ cents. Chlorine has $16.5/46.4 = 0.355$ of it, and $0.355 \times 2.5 = 0.89$ kWh.

*Look back.* For chlorine the largest number is a little less than twice the smallest one. For hydrogen it is nineteen times. The small product feels the rule most. The shares are rounded, so a row need not add up to 100 on the page.
:::

::: figure fig:fpr-three-ways {fig=t3-11-three-ways-to-share width=1}
The same 2.5 kWh, cut in three ways. The cut moves, and the length of the bar does not.
:::

The report of the makers does what an honest report should do. It computes everything twice more, with other rules. One kilogram of hydrogen then counts 0.64 kg CO₂e by mass and 4.92 kg by money. And about the many proposals for sharing the current it says that none of them has been accepted by all.

## A price can move it {#sec:fpr-price-moves}

Sharing by money has a property that one should know. Suppose the price of chlorine falls to one half, because fewer houses are built and less plastic pipe is sold. The plant does nothing new. No atom takes another way. Yet the share of the chlorine falls from 36 to 22 percent, and its footprint with it. If the price doubles, the share climbs to 52 percent.

::: figure fig:fpr-price {fig=t3-11-price-moves-the-share width=1}
Shares by money when only the price of chlorine changes. The middle row has the mean prices of 2010 to 2020.
:::

So a firm can print "our footprint for one kilogram has fallen by 39 percent" without having changed a screw. Sharing by mass has the opposite weakness. It knows no difference between a product and a by-product that hardly anybody wants. When a saw mill sells boards and gives away its dust, the dust would have to carry as much for a kilogram as the boards do.

Is there a right way, then? No instrument can find it, for the same reason as in Chapter 3, where a salt suddenly had a price (@sec:cta-same-salt). The carbon dioxide left through one chimney, and it carries no names. But there are *wrong* ways. The shares must add up to one, and the same rule must hold on both sides of a comparison.

::: example ex:fpr-three-favourites (Each seller takes the best rule)
The three products are sold by three firms. Each firm prints the smallest number that one of the three rules gives. How much of the 2.5 kWh does nobody carry?

*The favourites.* Chlorine by moles, 0.625 kWh. Sodium hydroxide by moles as well: 1.108 kWh for a kilogram, so 1.250 kWh for 1.128 kg. Hydrogen by mass: $1.159 \times 0.0284 = 0.033$ kWh.

*The sum.* $0.625 + 1.250 + 0.033 = 1.908$ kWh.

*Look back.* 0.59 kWh are missing, nearly a quarter. Each of the three numbers is honest by itself. Only the three together show the gap.
:::

## A larger line {#sec:fpr-larger-line}

Sometimes one need not cut at all. One can draw the line so large that everything lies inside.

A bakery counts 300 kg CO₂e for a day of bread. Its waste heat, 200 kWh, warms the water of a swimming pool next door. Another bakery makes the same bread with 280 kg, and its heat goes into the air. Which bread has the smaller footprint? (The numbers are invented.)

Who shares must now decide how much of the 300 kg belongs to the pool. Who draws a larger line asks another question: *what does it take to have the bread and the warm pool?*

- With the first bakery: 300 kg, and both are there.
- With the second bakery: 280 kg, and the pool needs a boiler. For 200 kWh of heat it burns gas for 40 kg. Together 320 kg.

The first bakery is ahead by 20 kg. Nobody had to cut a loaf into bread and heat.

::: figure fig:fpr-larger {fig=t3-11-larger-line width=1}
Two bakeries and one pool. The dotted line goes round both services, so nothing has to be shared.
:::

::: remark rem:fpr-larger-line (Sharing can be avoided)
If a product of the common process replaces something, draw the line round *both* uses. Then compare the two ways to do both. The price for this is a new question: what would have done the second job otherwise?
:::

This question is a real one. Suppose the pool has a heat pump and the current comes from wind. Then the second way counts $280 + 5 = 285$ kg, and the second bakery is ahead. The bread is the same, and the oven is the same. The neighbour decides.

You have used this way before. In Section 11.2 the thin bag took the place of a bin liner, and we subtracted the liner. That was a larger line, round the shopping *and* the kitchen bin. The report on the bags names its order of work: first look into the process more closely, then make the line larger, and share only if both do not help [@ukbags2011].

::: figure fig:fpr-check-likes {fig=t3-11-check-who-likes-which width=1}
A farm sells seed oil and the pressed cake that is left. Three rules, and what they do to one kilogram of each.
:::

::: check chk:fpr-likes (Check yourself)
1. Look at @fig:fpr-check-likes. Which rule does the seller of the oil print? Which one does the seller of the cake print?
2. The farm has a burden of 200 kg CO₂e for 40 kg of oil and 60 kg of cake. Show that the numbers of each row bring back the 200 kg.
3. The cake feeds cows and takes the place of 50 kg of soya, which would count 0.60 kg CO₂e for each kilogram. What does one kilogram of oil count with a larger line?
:::
