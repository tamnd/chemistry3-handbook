---
title: The Curve of Butane
---

Take ethane on paper, and put a methyl group in place of one hydrogen atom on each carbon. That is butane. Look along the middle bond of $\ce{CH3CH2-CH2CH3}$. Front and back each have two hydrogen atoms and one methyl group, and now you can *see* how far the back has turned. The three hills need not be equal, and neither need the valleys.

@fig:trn-three-views puts the three views of butane next to each other. The lighter tells you nothing about shapes. The formula tells you nothing either. Only the turn angle has a place for them.

::: figure fig:trn-three-views {fig=o1-05-three-views-butane width=1}
Butane in a lighter, some of its molecules, and the drawing that has a place for the turn angle $\varphi$ of the two methyl groups.
:::

## Six stops on one turn {#sec:trn-butane}

The turn angle $\varphi$ is now the angle between the two methyl groups. We stop at each 60°, as in @fig:trn-six-stops.

::: figure fig:trn-six-stops {fig=o1-05-six-stops width=1}
Six stops on a full turn of the middle bond, with the energies of the textbooks. Red groups at the back hide behind the front.
:::

Three stops are eclipsed and three are staggered. The staggered one at 180° is *anti*, with the methyl groups on opposite sides. The two at 60° and 300° are *gauche*. They are mirror images of each other, so they have the same energy. @fig:trn-butane-curve joins the stops by a curve.

::: figure fig:trn-butane-curve {fig=o1-05-butane-curve-turning width=1}
The energy of butane against the turn angle of its middle bond. The line goes through the textbook values 19, 3.8, 16 and 0 kJ/mol [@wikipediarotamer2026]. The points are from the curve fitted to measurements in the gas [@cccbdbrotation2022]. The red point is at 300°, and beside the curve you see the model and the circle for this angle.
:::

Read the curve like a road through hills. There are two hills of 16 kJ/mol and one of 19. The valley at 180° is the lowest, and the two others lie higher. A molecule in the lowest valley has to climb 16 kJ/mol to leave it. A molecule in a gauche valley needs only $16 - 3.8 = 12.2$ kJ/mol, so it leaves sooner.

The points lie lower than the line. In the gas the gauche valley is at 2.8 kJ/mol, and the hills are 15.2 and 16.6. A second method, from the light that the gas scatters, gave $2.76 \pm 0.09$ kJ/mol for the gauche valley [@balabin2009]. Most textbooks print 3.8, and with it they compute shares for all alkanes. We do the same, so that you can compare. But we shall look at both numbers when it matters.

## Where the other two prices come from {#sec:trn-other-prices}

::: example ex:trn-butane-prices (Two hills, two prices)
**Read the prices from the hills.** *The lower hill of butane is 16 kJ/mol high and the higher one 19. What does $\ce{CH3}$ over H cost, and $\ce{CH3}$ over $\ce{CH3}$?*

*Solution.* At 120° the hidden pairs are $\ce{CH3}$ over H, H over $\ce{CH3}$ and H over H. The last one costs 4.17 kJ/mol, so the first two share the rest:
$$ \frac{\qty{16}{kJ/mol} - \qty{4.17}{kJ/mol}}{2} = \qty{5.92}{kJ/mol}. $$
At 0° the hidden pairs are $\ce{CH3}$ over $\ce{CH3}$ and two times H over H:
$$ \qty{19}{kJ/mol} - 2 \times \qty{4.17}{kJ/mol} = \qty{10.66}{kJ/mol}. $$
With the unrounded third of 12.5 it is 10.67, and the list has 10.7.

*Check.* The prices must rise with the size of the groups, and they do: 4.2, 5.9, 10.7. The second methyl group adds much more than the first.
:::

@fig:trn-sum has the four hills that you know, each as a pile of three prices.

::: figure fig:trn-sum {fig=o1-05-sum-of-prices width=0.8}
Four eclipsed shapes and the prices of their hidden pairs in kJ/mol. The number on top is the sum before rounding.
:::

Three numbers made the list: 12.5, 16 and 19. So the hills of ethane and butane are not a test of it. Propane is one, and each larger alkane is another. The open database that gave us the points has no curve of propane, so our 14.3 kJ/mol still waits for its test. A list is worth its money when it foretells more hills than it was made from.

## Too close, but not hidden {#sec:trn-steric}

One number of the curve is not in the price list. At 60° no group hides another, and still gauche butane lies 3.8 kJ/mol above anti. What does it pay for? Look at the ends of the chain in @fig:trn-gauche-close.

::: figure fig:trn-gauche-close {fig=o1-05-gauche-close-look width=1}
The two hydrogen atoms of the ends that come nearest, from middle to middle. The distances are computed for bonds of 1.53 and 1.09 Å and all angles 109.5°.
:::

Two hydrogen atoms of the two methyl groups are only 1.87 Å apart. A hydrogen atom that is not bonded to its neighbour has a radius of about 1.20 Å [@wikipediavdwradius2026], so two of them should stay about 2.40 Å apart. The clouds overlap by half an ångström, and that costs energy.

This is **steric hindrance**: groups that are not bonded to each other need the same space. The name comes from the Greek word for solid. Torsional strain belongs to hidden bonds on neighbouring atoms. Steric hindrance belongs to two groups that are too close, wherever they sit in the molecule. @fig:trn-steric shows the same two atoms at three angles.

::: figure fig:trn-steric {fig=o1-05-steric-as-overlap width=1}
The nearest two hydrogen atoms of the ends, each with a sphere of radius 1.20 Å. Dark red is the space that both of them claim.
:::

At 0° the overlap is hardly larger than at 60°. There two such pairs stand face to face, and three bonds hide each other as well. That is how the shape gets to 19 kJ/mol.

A real molecule does not keep to the angles of our model. It opens its angles a little and turns on by some degrees until the push gets weaker. In the curve fitted to the gas the gauche valley is at 62° and not at 60°. So our 1.87 Å is what the molecule *avoids*, and the 3.8 kJ/mol are what is left after it has made room.

::: check chk:trn-butane
1. @fig:trn-check-pentane is one half of the curve of butane with four marked points. Which of them is anti, which is gauche, and which two are not conformers?
2. Why does the curve from 180° to 360° need no drawing of its own?
3. How much does a molecule need to go from B to D, and how much for the way back?
4. Is the energy at B torsional strain or steric hindrance? Give the reason in one sentence.
:::

::: figure fig:trn-check-pentane {fig=o1-05-check-pentane-stops width=0.8}
Butane from 0° to 180°.
:::
