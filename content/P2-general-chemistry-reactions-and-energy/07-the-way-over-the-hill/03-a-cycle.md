---
title: A cycle
---

In a school laboratory a teacher takes potassium iodide in place of yeast. It is a white salt, and it dissolves in peroxide without a colour. The liquid starts to fizz, and it goes on for an hour. Often it turns pale yellow. When the gas has stopped, all the iodide is still in the glass, apart from that trace of yellow.

This looks like a riddle. If the iodide touches nothing, how can it change anything? If it does react, why is it still there? Before we solve it, let us count.

::: example ex:cat-turns (How often is each ion needed?)
The teacher puts 0.50 g of potassium iodide (166.0 g in 1 mol) into 100 g of 3 percent peroxide. The iodide is
$$ \qty{0.50}{g} / \qty{166.0}{g/mol} = \qty{3.0e-3}{mol}, $$
and the peroxide is 0.0882 mol (@ex:cat-heat-same). For each iodide ion there are
$$ \qty{0.0882}{mol} / \qty{3.0e-3}{mol} = \qty{29}{} $$
molecules of peroxide. All of them fall apart. So each ion must have done its work again and again.
:::

@fig:cat-turns shows the share of one ion.

::: figure fig:cat-turns {fig=p2-07-turns width=0.8}
One iodide ion, violet, and its 29 molecules of peroxide. The water between them is left out. In truth there are about 60 molecules of water for each molecule of peroxide.
:::

A thing that is used once and is ready to be used again has gone round a circle.

## Once round {#sec:cat-once-round}

You have met the first step in Chapter 6. When an iodide ion meets a molecule of peroxide in the right way, it takes one of the two oxygen atoms. The second step sends the ion back.

::: reaction rxn:cat-peroxide (Peroxide falls apart)
$$ \ce{2H2O2 -> 2H2O + O2} $$
:::

::: mechanism mech:cat-iodide-cycle (Iodide goes round) {reaction=rxn:cat-peroxide intermediates="IO-"}
Step 1. Iodide takes an oxygen atom from the first molecule of peroxide, and water is left over. This is the slow step.
$$ \ce{H2O2 + I- -> H2O + IO-} $$
Step 2. The ion $\ce{IO-}$, [hypoiodite]{.idx}, meets a second molecule of peroxide. The oxygen atom goes into a molecule of $\ce{O2}$, and iodide is free again.
$$ \ce{H2O2 + IO- -> H2O + O2 + I-} $$
In water most of the $\ce{IO-}$ holds a proton and is $\ce{HOI}$, the hypoiodous acid of Chapter 6. The count of the steps is the same. That iodide and peroxide meet one to one in the first step, and that a second peroxide sends $\ce{HOI}$ back to iodide, comes from the measured orders of the vitamin C clock [@alsaleh2025].
:::

Add the two steps. $\ce{IO-}$ is made in step 1 and used in step 2, so it falls out. $\ce{I-}$ is used in step 1 and made in step 2, so it falls out too. What is left is the equation of the peroxide. @fig:cat-iodide-cycle draws the two steps as a circle. Chemists call it a [catalytic cycle]{.idx}.

::: figure fig:cat-iodide-cycle {fig=p2-07-iodide-cycle width=1 interactive=iodide-cycle}
One turn of the cycle. The violet atom with the cross is iodine. Two molecules of peroxide go in, two of water and one of oxygen come out.
:::

Follow the atoms with a finger. The iodine atom never leaves the circle. The oxygen atom that sits on it at the bottom came from the first peroxide, and it leaves at the left. In 100 g of peroxide with our half gram of salt, each ion goes round 15 times before the peroxide is gone.

## Why iodide can do it {#sec:cat-weak-bond}

Why does this road have a lower hill? Without a catalyst the two oxygen atoms must be pulled apart, and nothing new holds them until much later. That is the climb of 210 kJ/mol. With iodide the old bond does not have to break first. A new bond grows while the old one gives way, as @fig:cat-iodide-arrows shows with the curved arrows of volume P1.

::: figure fig:cat-iodide-arrows {fig=p2-07-iodide-arrows width=1}
Step 1 with its electrons. A pair of electrons of the iodide ion makes the new bond, and the pair of the $\ce{O-O}$ bond goes to the far oxygen. Then a proton changes place. Each picture has the charge −1.
:::

The iodide ion has four pairs of electrons and holds them loosely, for it is a large ion. The $\ce{O-O}$ bond is the weak place of the molecule: 210 kJ/mol against 463.5 for an $\ce{O-H}$ bond of water. @fig:cat-peroxide-3d shows this bond as the spine of a bent shape, open on both sides.

::: figure fig:cat-peroxide-3d {fig=p2-07-peroxide-3d width=1 interactive=peroxide-3d}
Hydrogen peroxide, with the places of the atoms from spectra of the gas [@herberth2021]. The two $\ce{O-H}$ bonds stand 114° apart when you look along the $\ce{O-O}$ bond.
:::

We draw no arrows for step 2. Several ways have been proposed for how two oxygen atoms find each other there, and we have no measurement that decides between them.

The profile of the circle has two hills, with $\ce{IO-}$ in the valley between them (@fig:cat-cycle-profile). Step 1 is the slow one, so its hill counts, and the 56 kJ/mol of @sec:another-path belong to it. For the second hill we have no number. We only know that $\ce{IO-}$ does not pile up, so the way out of the valley must be fast.

::: figure fig:cat-cycle-profile {fig=p2-07-cycle-profile width=1}
One turn of the cycle as an energy profile, in kJ/mol. The first height is the 56 kJ/mol of @sec:another-path. The depth of the valley and the second hill are only drawn.
:::

One profile shows one turn. At its end stands $\ce{I-}$ again, 189 kJ lower for the 2 mol of peroxide, and the next turn begins there.

## Two that the equation does not name {#sec:cat-two-hidden}

$\ce{I-}$ and $\ce{IO-}$ both take part, and the equation is silent about both. Yet one is the catalyst and the other an intermediate (@def:fas-intermediate). How do you tell them apart?

Look at the order of the steps. The catalyst is used first and made later. The intermediate is made first and used later. That is the whole test, and it works on paper.

In the flask the test is the amount. @fig:cat-catalyst-or-intermediate follows a small model: a substance A binds to a catalyst and becomes X, and X gives the product and sets the catalyst free. In (b) the catalyst starts high, dips and comes back to its old level. The intermediate starts at nothing, rises, and ends at nothing.

::: figure fig:cat-catalyst-or-intermediate {fig=p2-07-catalyst-or-intermediate width=1}
Amounts in a model cycle, computed step by step with chosen rate constants: 1.00 mmol/L of A and 0.20 mmol/L of the catalyst. At each time the catalyst and X add up to 0.20.
:::

Look at the dip. At 16 s more than half of the catalyst is bound. It is not missing. It is at work. If you stopped the reaction there and searched for the catalyst, you would find less than you put in. The definition speaks about the end.

::: pitfall pit:cat-no-part (The catalyst does not take part)
"A catalyst speeds up a reaction without taking part in it." Many books have had this sentence. A thing that takes no part cannot change a rate. The catalyst reacts in one step and is made again in another. Look at the whole cycle, and nothing has happened to it; look at one step, and it is a reactant.
:::

## Not always a catalyst {#sec:cat-role}

In the vitamin C clock of Chapter 6 the same two substances meet, and their first step is the same. But when the vitamin C is used up there, the iodide becomes iodine and the glass turns blue. Iodide is a reactant there. What is different?

The clock has acid in it and little peroxide. The $\ce{HOI}$ from step 1 meets iodide more often than peroxide, and with a proton the two become iodine and water. In our fizzing glass there is much peroxide and no acid, so the $\ce{HOI}$ mostly goes back to iodide. A little takes the other way, and that is the pale yellow.

So "catalyst" is not the name of a kind of substance, like "salt" or "metal". It is a role that a substance has in one reaction, under certain conditions. No substance is a catalyst on the shelf.

Real catalysts do wear out. Suppose a side step spoils one part in ten thousand of a catalyst each hour. In an afternoon nobody notices. After a year in a factory, 8760 hours, $e^{-0.876} = 0.42$ is left, and less than half of the catalyst works.

How fast does a cycle turn? In this glass each iodide ion goes round 15 times in about an hour, once in four minutes. It goes faster at the start, when there is much peroxide, and slower at the end. A molecule of catalase does the same job much faster. At their best, the catalases of 16 living things turned 54,000 to 833,000 molecules of peroxide in a second [@switala2002, abstract]. The circle is nearly the same. What does the enzyme do better?

::: check chk:a-cycle
1. High in the air a chlorine atom meets ozone: Cl + O₃ → ClO + O₂. Then ClO + O → Cl + ?. Complete the second step, add the two, and name the catalyst and the intermediate.
2. Suppose the teacher of @ex:cat-turns had taken 1.00 g of the salt and not 0.50 g. How many times does each ion go round? How does the time change?
3. A student stops a reaction in the middle and finds only 60 percent of the catalyst. "It is used up", she says. Which experiment tells whether she is right?
4. In step 1, count the electrons in the outer shells of $\ce{I-}$ and $\ce{H2O2}$ together, and then of $\ce{H2O}$ and $\ce{IO-}$.
:::
