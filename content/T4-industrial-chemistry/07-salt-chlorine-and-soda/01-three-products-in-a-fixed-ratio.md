---
title: Three Products in a Fixed Ratio
---

A factory for shirts can make more blue ones and fewer white ones. It is natural to think the same of a chemical works: it makes as much of each product as it can sell. For salt and electricity this is wrong. Count the electrons, and you see why.

## Two electrons, three products {#sec:brn-count}

A cell has two metal plates. The current brings electrons to one of them, the cathode, and takes them away from the other, the anode. At the anode chloride ions give up their electrons. At the cathode water takes them.

$$ \text{anode:}\quad \ce{2Cl- -> Cl2 + 2e-} $$ {#eq:brn-anode}

$$ \text{cathode:}\quad \ce{2H2O + 2e- -> H2 + 2OH-} $$ {#eq:brn-cathode}

Two electrons leave on one side, and the same two arrive on the other. So the two halves can only happen together, one molecule of chlorine for one molecule of hydrogen and for *two* hydroxide ions.

One thing is still open. On the side of the anode two negative ions have gone, and on the other side two have come. If nothing else moved, one side of the cell would fill with positive charge and the other with negative, and the current would stop in an instant. Something must cross the cell. In a modern cell this is the sodium: two ions of it go over to the side of the hydroxide. There they stand together as caustic soda.

::: figure fig:brn-three {fig=t4-07-three-from-one-cell width=1}
The count for one molecule of chlorine: two chloride ions, two electrons in the wire, two sodium ions through the wall. On the right are one molecule of hydrogen and two pairs of caustic soda. Not to scale.
:::

Add both halves and the sodium, and you have the whole cell:

$$ \ce{2NaCl + 2H2O -> Cl2 + H2 + 2NaOH} $$ {#eq:brn-cell}

::: definition def:brn-chlor-alkali (Chlor-alkali process) {lean="none: a definition"}
The **chlor-alkali process** splits a strong solution of salt in water with an electric current. Its three products are chlorine, caustic soda (sodium hydroxide in water) and hydrogen, always in the ratio of @eq:brn-cell.
:::

A word about words, for "soda" means two things in this trade. *Caustic soda* is sodium hydroxide, $\ce{NaOH}$, the soda of this cell. *Soda ash* is sodium carbonate, $\ce{Na2CO3}$, the soda of glass and of washing powder, and it comes in @sec:brn-stank. Where only "soda" stands in this section, it is the caustic one.

::: figure fig:brn-steps {fig=t4-07-count-by-steps interactive=count-the-pairs width=1}
The same cell, one pair of electrons after another. The counter below shows that no step gives only chlorine. In the online book the slider moves the steps. The printed page shows the cell after three of them.
:::

Try to cheat in @fig:brn-steps. Stop after the chlorine and leave out the soda. You cannot, for a step that takes electrons away without bringing them somewhere is no step. This is the whole answer to the opening question. Chlorine has two twins, and they are born in the same moment.

## From moles to tonnes {#sec:brn-tonnes}

::: example ex:brn-ratio (What comes with one tonne of chlorine)
How much salt does one tonne of chlorine need, and what comes with it?

The equation gives moles, and the molar masses give tonnes. One mole of chlorine has 70.90 g. It takes two moles of salt, $2 \cdot 58.44 = \qty{116.88}{g}$, and gives two moles of sodium hydroxide, $2 \cdot 40.00 = \qty{79.99}{g}$, and one mole of hydrogen, 2.016 g. Divide each by 70.90:

- salt: 1.648 t
- caustic soda: 1.128 t
- hydrogen: 0.0284 t, or 28.4 kg

And water: two moles are used up, $36.03/70.90 = \qty{0.508}{t}$. Test the sum. In go $1.648 + 0.508 = \qty{2.156}{t}$, and out come $1 + 1.128 + 0.028 = \qty{2.156}{t}$.

*Look back.* By mass the works makes *more* caustic soda than chlorine. The name "chlorine works" is a habit of speech. The third product is so light that you could forget it, but no works does: hydrogen catches fire easily, and air with 4 to 75 percent of it burns or explodes [@wikipediahydrogensafety2026]. But 28 kg of hydrogen are 14,000 moles, exactly as many as there are of the chlorine.
:::

::: figure fig:brn-tonne {fig=t4-07-one-tonne-of-chlorine width=1}
The account of one tonne of chlorine, as you will meet it for each product of this volume. The masses are computed from the equation. The electricity is computed for the least voltage, and @sec:brn-volts tells what a real cell takes.
:::

The word for this is *co-product*. The three products have the same rank. The equation does not say which one was wanted. If a works throws the hydrogen away, then hydrogen is waste *there*. Next door it may be the fuel for the boiler. The equation is the same, and the word changes with the person who buys.

## Two prices, one cell {#sec:brn-market}

What does a fixed ratio do to a market? Take a works and its account for one tonne of chlorine *and* 1.128 tonnes of soda. The electricity, the salt, the people and the building cost, let us say, 600 euros for this pair. All prices here are invented. The works lives if both products together bring this sum:

$$ 1 \cdot p_{\mathrm{Cl}} + \qty{1.128}{} \cdot p_{\mathrm{NaOH}} = 600. $$ {#eq:brn-two-prices}

Here $p_{\mathrm{Cl}}$ and $p_{\mathrm{NaOH}}$ are the prices of one tonne in euros. One equation with two unknowns has a whole line of answers (@fig:brn-prices).

::: figure fig:brn-prices {fig=t4-07-two-prices width=1}
All pairs of prices with which the works just lives. Invented costs. Below the line it loses money. When chlorine gets cheap, soda must get dear, or cells are shut down until it is.
:::

Now use it for your prediction. Fewer people want chlorine, so its price falls from A towards B. At the old price of soda the works would lose money, so it switches off some of its cells. But with the chlorine that is not made, soda is not made either. The soap makers still want as much of it as before. There is too little, they bid against each other, and the price of soda goes up until the pair pays again. So the soap gets *dearer*, because of a pipe that nobody bought.

It can even happen that chlorine has a price below zero. Then the works pays somebody to take it. Look at the left end of the line: the soda pays for everything.

::: check chk:brn-half-order (Half the chlorine)
::: figure fig:brn-check-half {fig=t4-07-check-half-the-chlorine width=1}
A works and its two customers. The maker of pipes sends a new order.
:::

The works made 300 t of chlorine a day, and all of it went to the maker of pipes. Now he takes only 150 t.

1. How much soda did the works make before, and how much does it make if it keeps to the new order?
2. The director says: "Then we let the cells run as before and let the chlorine out." Why is this no way out?
3. The paper mill needs 300 t of soda a day. How much of it must come from somewhere else? Name one place from which soda could come without chlorine. (You may guess. @sec:brn-ring gives the answer.)
:::

At home chlorine meets you in one place: bleach is made from it, by plants. Bleach has one rule, and it has no exception. *It is never mixed with anything*, with no other cleaner, no acid and no ammonia. People have died from such mixtures in kitchens and bathrooms [@njbleach2026]. Bleach is used by itself, as its label says, with a window open.
