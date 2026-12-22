---
title: Two halves of one deed
---

In a school laboratory a copper wire hangs in a solution of silver nitrate. In an hour the wire has a fur of silver needles, and the water turns blue. Copper now plays the part that zinc had before: it gives, and silver takes. Write it down in the same way as last time:

<!-- chb:allow Q003 the text shows an equation whose charge is not balanced yet -->
$$ \ce{Cu + Ag+ -> Cu^2+ + Ag} \qquad \text{(wrong)} $$

One copper atom and one silver atom stand on each side, so the atoms are in order. Look at the charge. There is one plus on the left and there are two on the right. A plus came from nowhere. The equation breaks a law that is as strict as the law for atoms (@sec:eqp-charge of this volume): charge is conserved.

The mistake is easy to see when you ask one metal at a time. A copper atom that becomes $\ce{Cu^2+}$ gives *two* electrons. A silver ion needs only *one* to become an atom. In @fig:ele-two-halves the two pieces do not fit, and a second silver ion repairs it.

::: figure fig:ele-two-halves {fig=p2-11-two-halves width=1}
Electrons as pins. A copper atom offers two pins, and a silver ion has one hole. No pin may stay free, so one copper atom needs two silver ions.
:::

Each piece of the puzzle is a [half-reaction]{.idx}, an equation with the electrons written in it:

$$ \ce{Cu -> Cu^2+ + 2e-} $$
$$ \ce{Ag+ + e- -> Ag} $$

Take the second one twice, add the two, and strike out the two electrons that stand on both sides:

$$ \ce{Cu + 2Ag+ -> Cu^2+ + 2Ag} $$

Now the charge is two plus on both sides. No electron is left in the sum, and none may be left. Water holds no store of free electrons, so what one side gives, the other side must take at the same time.

## When oxygen and hydrogen come along {#sec:ele-the-method}

Metals are easy. In most redox reactions of water, atoms of oxygen and hydrogen change their places too, and guessing takes long. The halves turn it into bookkeeping. There is no luck in it, because there is always one next step.

::: derivation der:ele-half-reactions (A redox equation from its halves) {lean="none: a procedure of bookkeeping; the count of atoms and charge is checked by chb for each equation"}
We want the equation for a reaction in acidic water, and we know what goes in and what comes out. Take the reaction in which peroxide turns iodide into iodine and becomes water itself.

*Step 1. Find the two elements that change, and give each its own half.* Oxygen goes from −1 to −2, iodine from −1 to 0:
<!-- chb:allow Q002 the text shows an equation whose atoms are not balanced yet -->
$$ \ce{H2O2 -> H2O} \qquad \ce{I- -> I2} $$

*Step 2. Balance those two elements.* One molecule of peroxide makes two of water, and two iodide ions make one molecule of iodine.

<!-- chb:allow Q003 the text shows an equation whose charge is not balanced yet -->
*Step 3. Balance oxygen with $\ce{H2O}$, then hydrogen with $\ce{H+}$.* We may add these, because acidic water has plenty of both. The first half needs two hydrogen atoms on the left: $\ce{H2O2 + 2H+ -> 2H2O}$. The second half needs nothing.

*Step 4. Balance the charge with electrons.* Electrons are the only thing left to add. The first half has two plus on the left and none on the right, so two electrons go to the left. The second half has two minus on the left, so two electrons go to the right:
$$ \ce{H2O2 + 2H+ + 2e- -> 2H2O} \qquad \ce{2I- -> I2 + 2e-} $$

*Step 5. Multiply until both halves move the same number of electrons, and add.* Here both have two:
$$ \ce{H2O2 + 2I- + 2H+ -> I2 + 2H2O} $$

Why can this not fail? Each half has the same atoms and the same charge on both sides after step 4. A sum of balanced equations is balanced. And the count of electrons in step 4 must agree with the oxidation numbers of step 1, which is a free check: two O atoms go down by one each, so two electrons.
:::

This is the slow step of the clock, @rxn:fas-slow-step. What about the fast one, where vitamin C takes the iodine away? Its first half is the last one turned around, $\ce{I2 + 2e- -> 2I-}$. The vitamin C gives the electrons:

$$ \ce{C6H8O6 -> C6H6O6 + 2H+ + 2e-} $$

So the iodine in the glass takes two electrons from vitamin C and hands them to the peroxide. Then it comes back for the next two. It is a ferry, as @fig:ele-clock-as-redox shows, and this is why a little iodide can serve much more vitamin C.

::: figure fig:ele-clock-as-redox {fig=p2-11-clock-as-redox width=1}
The clock of Chapter 6 as a road for electrons. Two of them go from one molecule of vitamin C to one molecule of peroxide, and iodine carries them. The step on the right is the slow one.
:::

When the vitamin C is gone, nobody loads the ferry any more. It stays on the far side as $\ce{I2}$, and with starch you see it.

## Twelve electrons in one breath {#sec:ele-breath}

In 1954 Robert Borkenstein of Indianapolis asked for a patent on a box for the police [@borkenstein1958]. A driver blew into it. The last part of the breath, from the bottom of the lungs, went through a small glass tube with a yellow liquid, and the more alcohol was in the breath, the paler the liquid became. The yellow is the dichromate ion, $\ce{Cr2O7^2-}$. It takes electrons from the alcohol and becomes $\ce{Cr^3+}$. Dichromate is poisonous and can cause cancer, so this is a thing to read about and not to try.

::: example ex:ele-breath-tester (How much alcohol can the tube count?)
Alcohol is ethanol, $\ce{CH3CH2OH}$, and hot dichromate in acid turns it into ethanoic acid, $\ce{CH3COOH}$. According to the patent the liquid in the tube holds \qty{0.75}{mg} of potassium dichromate, $\ce{K2Cr2O7}$. How much ethanol uses all of it up?

*The dichromate half.* Balance Cr, then O with seven $\ce{H2O}$, then H with $\ce{14H+}$. The charge is $14 - 2 = +12$ on the left and $2 \times 3 = +6$ on the right, so six electrons go to the left:
$$ \ce{Cr2O7^2- + 14H+ + 6e- -> 2Cr^3+ + 7H2O} $$

*The ethanol half.* The product has one more O, so one $\ce{H2O}$ goes in. Then the left side has eight H and the right side four, so four $\ce{H+}$ come out, and four electrons with them:
$$ \ce{CH3CH2OH + H2O -> CH3COOH + 4H+ + 4e-} $$

*The sum.* Six and four have twelve as their first common multiple. Take the first half twice and the second three times, and strike out what stands on both sides:
$$ \ce{2Cr2O7^2- + 3CH3CH2OH + 16H+ -> 4Cr^3+ + 3CH3COOH + 11H2O} $$

*The amount.* The molar mass of $\ce{K2Cr2O7}$ is \qty{294.18}{g/mol}, so \qty{0.75}{mg} is \qty{2.55e-6}{mol}. Three ethanol go with two dichromate, which makes \qty{3.82e-6}{mol} of ethanol. With \qty{46.07}{g/mol} this is \qty{0.176}{mg}.

The patent itself says 0.187 mg, about 6 percent more. It does not show the calculation, so we cannot say where the difference comes from.
:::

A tenth of a milligram of alcohol is a drop little more than half a millimetre wide. The tube turns it into a colour, and the balanced equation turns the colour into a number, as in @fig:ele-breathalyser. This is what the coefficients are good for. With a wrong 1 to 1 in place of 2 to 3, the box would report two thirds of the alcohol that is there, and some drunk drivers would drive on.

::: figure fig:ele-breathalyser {fig=p2-11-breathalyser width=1}
Five glass tubes of the breath tester after breath with different amounts of ethanol. The bars show the part of the dichromate that is left, computed from the balanced equation. The depth of the yellow follows the bars. A drawing.
:::

## And without acid? {#sec:ele-base}

Soap, bleach and most batteries in the shop are basic, and there $\ce{H+}$ is rare. You do not need a second method. Balance as if there were acid. Then add to both sides as many $\ce{OH-}$ as there are $\ce{H+}$, and each pair becomes one $\ce{H2O}$. The half in which the oxygen of the air takes electrons shows it:

$$ \ce{O2 + 4H+ + 4e- -> 2H2O} \quad \text{(acid)} \qquad\qquad \ce{O2 + 2H2O + 4e- -> 4OH-} \quad \text{(base)} $$

Four $\ce{OH-}$ came in on both sides. On the left they made four water molecules, and two of those cancel against the right. The number of electrons did not change. It never does, because it depends on nothing but the oxidation numbers.

::: check chk:two-halves
<!-- chb:allow Q003 the text shows an equation whose charge is not balanced yet -->
1. Balance $\ce{Al + Cu^2+ -> Al^3+ + Cu}$ from its halves. How many electrons does the balanced equation move?
<!-- chb:allow Q003 the question shows an equation whose charge is not balanced yet -->
2. Someone writes the half $\ce{MnO4- + 8H+ -> Mn^2+ + 4H2O}$ and says that it is balanced. What is missing, and on which side? Check it with the oxidation numbers.
3. In the clock, why must you count two electrons for one molecule of peroxide and not one?
:::

On paper the two halves are now apart. In the beaker they still happen in the same place, atom beside atom, and the electrons take the shortest way. Can you pull the halves apart in the glass as well?
