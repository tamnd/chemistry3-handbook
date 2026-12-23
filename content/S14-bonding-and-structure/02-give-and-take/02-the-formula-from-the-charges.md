---
title: The formula from the charges
---

You pick up a grain of salt, and you feel no tingle. It does not jump to your hand, and it does not lift your hair. Yet the grain is full of charge. How can both be true?

There is only one way. For all the plus in the grain there is the same amount of minus.

::: model mod:giv-zero-sum (The charges add up to zero) {lean="none: a rule that sums up experience with salts, with nothing to prove"}
A salt is made of positive and negative ions. In each piece that you can see, the charges of all ions add up to zero.
:::

This plain rule is a strong tool. It gives you the formula of a salt when you know the two ions, and you need no list to learn by heart.

## Teeth and gaps

Think of an ion as a tile. A positive ion has one tooth for each charge, and a negative ion has one gap for each charge. The tiles must fit with no tooth and no gap left over. How do $\ce{Al^3+}$ and $\ce{O^2-}$ fit? Try it in your head before you look at @fig:giv-tiles-that-fit.

::: figure fig:giv-tiles-that-fit {fig=s14-02-tiles-that-fit width=1}
Two aluminium tiles have six teeth, and three oxide tiles have six gaps. No smaller number of tiles fits. This picture is wrong about the shape: real ions are round, and they fit in every direction.
:::

One tile of each leaves a tooth over. Two tiles of aluminium and three of oxygen fit. So there are two aluminium ions for each three oxide ions, and the formula is $\ce{Al2O3}$.

## Three steps {#sec:giv-three-steps}

You can do the same without tiles. @fig:giv-formula-in-three-steps shows the way for magnesium and fluorine.

::: figure fig:giv-formula-in-three-steps {fig=s14-02-formula-in-three-steps width=1}
From the ions to the formula. The small numbers count ions, and the charges are gone in the last step.
:::

1. Write the two ions with their charges, the metal first.
2. Find the smallest numbers of ions with the sum zero.
3. Write these numbers small and low behind the symbols. Leave out a 1, and leave out the charges.

::: example ex:giv-aluminium-oxide (Aluminium oxide)
The ions are $\ce{Al^3+}$ and $\ce{O^2-}$. One of each gives $+3 - 2 = +1$, and that is not zero.

Which number can be made from threes and also from twos? The smallest one is 6. It takes two aluminium ions, $2 \times 3 = 6$, and three oxide ions, $3 \times 2 = 6$.
$$ 2 \times (+3) + 3 \times (-2) = 0 $$
The formula is $\ce{Al2O3}$. This is the thin, hard skin that keeps a window frame of aluminium from being eaten by the air.
:::

::: pitfall pit:giv-crossing (Crossing the numbers)
Some people swap the two numbers crosswise: 3 goes to the oxygen and 2 to the aluminium. For $\ce{Al2O3}$ this works. For $\ce{Mg^2+}$ and $\ce{O^2-}$ it gives "$\ce{Mg2O2}$". But one ion of each is enough, $+2 - 2 = 0$, and the formula is $\ce{MgO}$. If you swap, look for a common factor afterwards.
:::

## Ions made of several atoms

Not every ion is a single atom. In gypsum, chalk and fertilizer you find small groups of atoms that stay together and carry one charge for the whole group. @fig:giv-ions-with-more-atoms has the ones that you meet most often. What holds the atoms inside such a group is the topic of Chapter 4.

::: figure fig:giv-ions-with-more-atoms {fig=s14-02-ions-with-more-atoms width=1}
Six ions that are made of more than one atom. Each group is one tile, with the charge of the whole group.
:::

If a formula needs such a group more than once, put brackets round it. The small number behind the bracket counts the whole group.

::: example ex:giv-with-a-group (Calcium and phosphate)
Your teeth and bones have a relative of this salt. The ions are $\ce{Ca^2+}$ and $\ce{PO4^3-}$. The smallest number that both twos and threes can make is 6. So three calcium ions and two phosphate groups are needed:
$$ 3 \times (+2) + 2 \times (-3) = 0 $$
The formula is $\ce{Ca3(PO4)2}$. How many oxygen atoms does it count? There are $2 \times 4 = 8$. Without the brackets the formula would read "$\ce{Ca3PO42}$", with 42 oxygen atoms.
:::

## The same thing in the words of grade 7 {#sec:giv-valence}

Your first chemistry book may not speak about ions here. It may say that magnesium has the valence II and chlorine has the valence I. For a salt this is the same number. The *valence* of an element in a salt is the size of the charge of its ion, without the sign. @fig:giv-valence-card shows both ways side by side.

::: figure fig:giv-valence-card {fig=s14-02-valence-card width=0.9}
Magnesium chloride, once with charges and once with valences. The two rules ask for the same equal products.
:::

With valences the rule reads: the small number times the valence is the same on both sides. For $\ce{MgCl2}$ this is $1 \times 2 = 2 \times 1$. For substances without ions, such as water, the word has another meaning. Chapter 4 explains that one.

## One step further

Let the positive ion have the charge $+p$ and the negative one the charge $-q$. If a salt has $x$ positive and $y$ negative ions, then
$$ x\,p = y\,q. $$
The choice $x = q$ and $y = p$ always works, and that is why the numbers can be swapped. The smallest choice comes when you divide both by their greatest common factor. For $\ce{Al^3+}$ and $\ce{O^2-}$ this factor is 1. For $\ce{Mg^2+}$ and $\ce{O^2-}$ it is 2. A third kind of ion changes nothing in the rule. In $\ce{KAl(SO4)2}$ the sum is $1 + 3 - 2 \times 2 = 0$.

::: check chk:the-formula-from-the-charges
1. Write the formula of the salt from $\ce{Ca^2+}$ and $\ce{Cl-}$, and of the one from $\ce{Na+}$ and $\ce{O^2-}$.
2. Iron oxide has the formula $\ce{Fe2O3}$. Which charge has the iron ion in it?
3. Which formula is right for ammonium sulfate, from $\ce{NH4+}$ and $\ce{SO4^2-}$: $\ce{NH4SO4}$, $\ce{(NH4)2SO4}$ or $\ce{NH4(SO4)2}$?
:::
