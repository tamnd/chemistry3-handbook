---
title: Where it ends
---

A model that fits on one sheet has left out much. This section makes the list, puts one thing back, and then shows what stands firm without any number at all.

## What is left out {#sec:huc-what-is-left-out}

@fig:huc-left-out has the three large gaps.

*The push of the electrons.* Two electrons at one atom cost nothing in the model. You have seen the price: a dipole of azulene that is six times too large, and a $\beta$ from light that does not fit the one from heat. Chapter 13 puts the push in.

*The frame.* It holds still in the model. In truth a ring stretches or turns if this helps. The ring of eight carbon atoms gives up being flat and becomes a tub (@sec:rng-too-little-hydrogen).

*Neighbours that are not equal.* A short bond has a stronger coupling than a long one, and the table knows only "yes" and "no".

::: figure fig:huc-left-out {fig=q1-12-what-is-left-out width=1}
Three things that the table of zeros and ones does not know: two electrons at one atom push each other, the frame can bend, and a long bond couples less than a short one.
:::

The fourth gap was the overlap, and this one we can close now. Let the overlap of two neighbours be $s$ in place of zero. The matrix of the overlaps is then $\mathsf 1 + s\,\mathsf A$, with the *same* table $\mathsf A$. So the functions stay exactly what they were, and only the levels move:
$$ E = \alpha + \frac{x}{1 + s\,x}\,\beta', \qquad \beta' = \beta - s\,\alpha. $$ {#eq:huc-overlap}
With $s$ = 0.25 the levels of benzene go from 2, 1, −1 and −2 to 1.33, 0.80, −1.33 and −4.00. The filled levels come closer together, and the empty ones fly up. Electrons that push apart now lose more than binding ones win. You can compute the gains again in one line each. Benzene still gains, $1.07\beta'$. And the square, for which the simple model found zero, *loses* $0.53\beta'$ against two separate double bonds. The order of the levels, the pairs, the coefficients and the filling have not changed. That is what we meant by a brave step: Hückel left out something large that hardly touches the answer.

## Stars on atoms {#sec:huc-stars}

Now put away the numbers. Take a pencil and the drawing of a molecule. Put a star on any atom. Its neighbours get none, their neighbours get a star again, and so on. If you come round and no star sits beside a star, and no two atoms without a star are neighbours, the molecule is an **alternant hydrocarbon** (@fig:huc-stars-on-atoms). Each chain can do it, and each molecule whose rings have an even number of corners. A ring of five cannot.

::: figure fig:huc-stars-on-atoms {fig=q1-12-stars-on-atoms width=1}
Star every second atom. It works for naphthalene and for the branch with four atoms. In azulene two neighbours end up equal, whatever you do, because the rings have an odd number of corners.
:::

What is this game good for? Take a function that fits, with the number $x$, and change the sign at all atoms with a star. At an atom *without* a star all neighbours have changed, and the sum of the neighbours is now $-x$ times the coefficient. At an atom *with* a star the neighbours are as before, but the atom itself has changed its sign, and again the factor is $-x$. So the new list fits too, with $-x$.

::: law law:huc-pairing (The pairing rule) {concept=alternant-hydrocarbon evidence=lab:huc-what-is-beta lean="none: a proof with signs is in the text; planned for the Lean phase"}
In an alternant molecule the levels lie in pairs, $\alpha + x\beta$ and $\alpha - x\beta$. The two functions of a pair have the same squares at each atom. If there are $k$ more atoms with a star than without, at least $k$ levels lie exactly at $\alpha$. And if each atom brings one electron, each atom has exactly one electron in the cloud.
:::

The last sentence is why the charge map of naphthalene is empty. It is also why its two border functions look the same, and so why it does not have the colour of azulene. One pencil and two minutes, and half of the blue is explained. Charles Coulson and Stanley Rushbrooke published the rule in 1940 [@coulson1940].

::: figure fig:huc-pairs-around-alpha {fig=q1-12-pairs-around-alpha width=1}
Levels of naphthalene and of azulene. On the left each level below $\alpha$ has a partner above it at the same distance. On the right none has.
:::

## Two electrons and two zeros {#sec:huc-two-zeros}

::: example ex:huc-four-with-two-zeros (Three around one)
*A carbon atom has three others around it, and each of the four brings one electron to the cloud. What are the levels, and where do the electrons go?*

*Stars.* Star the three outer atoms. The one in the middle has none. Three minus one is two, so at least two levels lie at $\alpha$.

*Levels.* The other two are a pair. The rule of the neighbours for the outer atoms gives $c_\text{mid} = x\,c_\text{out}$, and for the middle one $3c_\text{out} = x\,c_\text{mid}$. So $x^2 = 3$, and $x = \pm 1.732$.

*Filling.* Two electrons go to 1.732. The other two have two equal places at $\alpha$. No drawing with two double bonds is possible for this molecule, and now you see why: two electrons do not find a partner.
:::

In an atom two electrons in two equal levels take one each, with parallel spins. The molecule, trimethylenemethane, does the same. It was caught in a frozen glass at −196 °C, and it has two parallel spins in its lowest state [@wikipediatrimethylenemethane2026].

But look at the square. It also has two electrons and two levels at $\alpha$, and still it becomes a rectangle, with all spins in pairs. @fig:huc-two-electrons-two-zeros shows the difference. In the molecule with three arms the two functions share atoms. If the spins are parallel, the two electrons never meet there, and this pays. In the square you can choose the two functions so that they have *no* atom in common. The electrons do not meet anyway, and parallel spins bring next to nothing. So the square is free to take the other way out.

::: figure fig:huc-two-electrons-two-zeros {fig=q1-12-two-electrons-two-zeros width=1}
Two molecules with four atoms, four electrons and two levels at $\alpha$. In the upper one the two functions at $\alpha$ share atoms. In the lower one they have no atom in common.
:::

## What does this number not say? {#sec:huc-what-this-number-does-not-say}

Your computer will give you $8.000\beta$ for benzene, with as many zeros as you like. What does it not say?

- It does not say how *stable* a molecule is. It compares one cloud with another cloud. Cyclobutadiene is not gone after a second because its number is bad. It is gone because a second one comes by.
- It does not say anything about a molecule that is not flat.
- It gives no colour and no charge that you may print with a unit.

And what may you trust? The *order* of the levels, the *signs* of the functions, the place where charge goes, the bond that is short, the number of electrons without a partner. These come from the table of who sits next to whom, and this table is right. Use Hückel for "which one" and never for "how much".

::: check chk:huc-where-it-ends
1. Which of these can you star: a chain of seven atoms, a ring of three with a tail, a ring of eight, four rings of six in a row?
2. The benzyl radical has seven carbon atoms and seven electrons in the cloud. Without computing: where is its highest filled level, and how many electrons has each atom?
3. Why do the *functions* not change when the overlap is put back?
4. For which of these questions would you ask this model? The length of the wave that a new dye takes in; the shortest bond in a flat ring; the heat of burning of naphthalene; the carbon atom of azulene with the most electrons.
:::
