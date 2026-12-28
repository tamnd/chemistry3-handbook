---
title: A fire inside
---

In the furnace of Section 3.2 the fire is outside and the gas is inside, with a hot steel wall between them. The wall is the weak point. So why not leave it out and light the fire *in* the gas?

## The sum of two heats {#sec:rfm-sum}

::: figure fig:rfm-fire-inside {fig=t4-03-fire-inside width=0.95}
A vessel with a flame at the top and a bed of nickel below. The thick lining keeps the heat away from the steel. The picture shows an idea and has no scale.
:::

Methane, steam and a little oxygen come in at the top (@fig:rfm-fire-inside). A part of the methane burns. That makes the gas hot. Below the flame, in the bed, the rest of the methane reacts with steam and takes this heat up again. When the gas leaves, it still has 950 to 1100 °C [@wikipediasteamreforming2026], hotter than a tube of steel would bear. The vessel has a wall, too, but no heat has to go through it. So it can be thick, and lined with stone inside.

::: definition def:rfm-autothermal-operation (Autothermal operation) {lean="none: a definition, with nothing to prove"}
*Autothermal operation* is **operation that feeds its own heat**: a reaction that gives heat and a reaction that takes heat run in the same vessel, and the first one pays for the second one, so that no heat comes from outside.
:::

*Auto* means "self", and *thermal* means "with heat". It heats itself.

How much oxygen does it take? Let $x$ mol of oxygen come with one mole of methane. Burning takes two oxygen for each methane,
$$ \ce{CH4 + 2 O2 -> CO2 + 2 H2O} , \qquad \Delta H^\circ = \qty{-802.3}{kJ/mol} , $$ {#eq:rfm-burning}
so $x/2$ mol of methane burns, and $1 - x/2$ mol is left for the steam. The heat that goes into the gas is
$$ q(x) = \qty{206.1}{} \left(1 - \frac{x}{2}\right) - \qty{802.3}{} \cdot \frac{x}{2} \quad \text{in kJ} . $$ {#eq:rfm-sum}

::: figure fig:rfm-sum-of-two-heats {fig=t4-03-sum-of-two-heats width=1 interactive=rfm-sum-of-two-heats}
The two heats and their sum, for one mole of methane. Where the sum crosses zero, no fire is needed outside. In the moving version you set the oxygen and see what comes out.
:::

::: example ex:rfm-no-fire-outside (Without any fire outside)
*The question.* With how much oxygen is the sum zero?

*The equation.* $206.1 - 103.05\,x - 401.15\,x = 0$, so $x = 206.1/504.2 = 0.409$ mol.

*The methane that burns.* Half of it, 0.204 mol. A fifth of the methane pays for the other four fifths.

*Test it.* Four fifths, 0.796 mol, take $0.796 \times 206.1 = 164$ kJ. The burned part gives $0.204 \times 802.3 = 164$ kJ. It fits.

*Look back.* This is the smallest amount. In our account everything has 25 °C at the beginning and at the end. A real gas must also be warmed up, and it leaves hot. So a real plant takes more oxygen.
:::

What does it cost? Burned methane gives no hydrogen of its own. Follow the account to the end, with all the carbon monoxide shifted: one mole of methane with steam can give 4 mol of hydrogen, and each mole of oxygen takes two of them away, because it turns them into water. With 0.409 mol of oxygen 3.18 mol are left.

And yet this is hardly worse than the tubes in the fire. *There*, too, about a sixth of the methane burns, only in another place. The two ways differ in other things. The tubes need steel that can bear the heat. The fire inside needs oxygen, and somebody has to take it out of the air first. In return all the carbon dioxide leaves in *one* pipe, and no part of it goes up a chimney. We come back to this in Section 3.5.

The ratio changes as well. Tubes give a gas with a ratio of 3 and more. With oxygen and steam it is about 2.5, and with oxygen and carbon dioxide about 1 [@wikipediasteamreforming2026]. Look at the ruler in @fig:rfm-ratio-ruler: that is closer to methanol and to the long chains.

## Air instead of oxygen {#sec:rfm-air}

Pure oxygen is dear, because it must be separated from nitrogen. For one customer this work would even be foolish. Ammonia needs hydrogen *and* nitrogen, three to one.

::: figure fig:rfm-air-brings-nitrogen {fig=t4-03-air-brings-nitrogen width=1}
A gas for ammonia. First the tubes, then a fire inside, and it burns with air. The nitrogen of the air is not a burden here.
:::

So the plant puts two reactors in a row (@fig:rfm-air-brings-nitrogen). In the tubes most of the methane reacts. Then air comes in. Its oxygen burns away and gives heat for the rest of the methane. Its nitrogen passes through and is already the partner for Chapter 4 [@schueth2026].

How much air? Now the *nitrogen* decides. Air has 3.73 nitrogen for each oxygen (with 78.1 and 20.9 percent). If $x$ mol of oxygen come in, there are $3.73\,x$ mol of nitrogen and $4 - 2x$ mol of hydrogen, and the ratio must be 3:
$$ 4 - 2x = 3 \times \qty{3.73}{}\,x , \qquad x = \frac{4}{\qty{13.2}{}} = \qty{0.30}{} . $$
With it come 1.13 mol of nitrogen, and 3.40 mol of hydrogen are left.

That is less oxygen than the 0.41 of the example. So the air cannot pay for all the heat, and the tubes in front of it have to do the rest. This is why such a plant has both.

One gas, two jobs, no separation. When you look at a flow sheet, ask of each stream: does it do a second job somewhere? In good plants the answer is often yes.

::: check chk:rfm-fire
1. In @fig:rfm-sum-of-two-heats, what is the sum at 0.2 mol of oxygen? What does its sign mean for the plant?
2. Why can the vessel with the fire inside be hotter than the tubes?
3. A methanol plant and an ammonia plant both want a fire inside. Which one takes air, which one takes oxygen, and why?
4. Which place in the plant does the burned part of the methane take in a furnace with tubes?
:::
