---
title: The unit that comes back
---

The bowl said that there are different substances. It did not say what they are made of. So now we look at one molecule, and it is long. How do you draw a thing that is too long for the page?

## Look for the repeat {#sec:btl-look-for-the-repeat}

@fig:btl-find-the-unit shows a short piece from the middle of a chain. It is polypropylene, the plastic of many caps. Follow the line from the left. At every second corner a short branch sticks out, a $\ce{CH3}$ group. Then it all begins again, and again.

::: figure fig:btl-find-the-unit {fig=m1-01-find-the-unit-in-a-chain width=1 interactive=btl-slide-the-window}
A piece of polypropylene with twelve carbon atoms in the chain. One window holds the smallest piece that comes back. In the moving version you slide the window along the chain.
:::

A wallpaper has the same trick. You need not print the whole wall in the catalogue. One square with the pattern is enough, and the words "and so on".

What is the smallest piece here? One corner with a branch and one corner without it: $\ce{-CH2-CH(CH3)}{-}$. Copy this piece, push the copy along by its own length, and it lies exactly on the next one. If you make the window larger, you print the pattern twice. If you make it smaller, something is missing.

::: definition def:btl-repeat-unit (Repeat unit) {lean="none: a definition"}
The **repeat unit** of a chain is the smallest piece from which you can build the whole chain by setting copies of it one behind the other, always in the same direction.
:::

Now push the window along by one corner only. It begins at the branch and ends at the plain corner. Has it become wrong? No. The piece inside is still the smallest one that comes back, and copies of it build the same chain. A wallpaper has no first square. Where you begin to cut is up to you.

::: figure fig:btl-where-brackets-cut {fig=m1-01-where-brackets-cut width=1}
The chain of a drink bottle, cut at three different places. All three pieces are right, and all have the same atoms.
:::

@fig:btl-where-brackets-cut does this with the plastic of the bottle, poly(ethylene terephthalate) or PET. Its unit is longer. It has a ring, two $\ce{C=O}$ groups, two oxygen atoms in the chain and two $\ce{CH2}$ groups. The three cuts look different. Count the atoms of each, and you find $\ce{C10H8O4}$ three times.

## Two brackets and a letter {#sec:btl-two-brackets}

Now we can draw a molecule that is longer than the page. We draw one unit and leave a bond open on each side. We put brackets across the two open bonds, and a small $n$ behind them. This is the drawing on the stamp:

$$ \ce{[-CH2-CH(CH3)-]_n} $$

::: definition def:btl-bracket (What the brackets promise) {lean="none: a convention of drawing"}
A piece between two brackets stands for a chain in which this piece comes $n$ times, end to end. The bond that leaves on the right goes to the left side of the next piece. The letter $n$ is a mean number, for the chains of a real sample do not all have the same length.
:::

Two things are easy to overlook. The brackets cut through a *bond* and never through an atom. And the same sort of bond is cut on both sides, or else the pieces do not fit together. @exr:btl-which-bracket has a drawing in which this goes wrong.

The unit of @fig:btl-where-brackets-cut has a mass, and with it comes the first sum of this book.

::: example ex:btl-units-in-pet (How many units has a chain of PET?)
A chain of PET weighs 20,000 g for one mole of chains. One repeat unit, $\ce{C10H8O4}$, has
$$ 10 \times \qty{12.011}{} + 8 \times \qty{1.008}{} + 4 \times \qty{15.999}{} = \qty{192.17}{g/mol}. $$
So the chain has
$$ n = \frac{\qty{20000}{g/mol}}{\qty{192.17}{g/mol}} = 104 $$
units. Each unit has ten atoms in a row in its backbone, if you take the short way round the ring. So this is a molecule with a thousand steps from one end to the other.
:::

::: example ex:btl-chains-in-a-bottle (How many chains has a bottle?)
An empty bottle weighs 25 g. We let all its chains have the 20,000 g/mol of the last example. Then
$$ \frac{\qty{25}{g}}{\qty{20000}{g/mol}} \times \const[4]{N_A} = \qty{7.5e20}{} $$
chains are in it. For each person on Earth this is about ninety thousand million chains. It also tells you something about a "giant" molecule. A chain is a giant beside water, and it is still far too small to see.
:::

## What sits at the ends? {#sec:btl-what-sits-at-the-ends}

The drawing with the brackets has two open bonds. A real chain cannot have open bonds. It stops somewhere, and something sits there.

::: definition def:btl-end-group (End group) {lean="none: a definition"}
An **end group** is the group of atoms at one end of a chain. It is not part of a repeat unit. A chain without branches has two of them.
:::

@fig:btl-the-two-ends has a short chain of PET. On the left it ends with $\ce{H}$, so there is an alcohol group. On the right it ends with $\ce{OH}$, and that makes an acid group. The two together are one molecule of water, 18.02 g/mol.

::: figure fig:btl-the-two-ends {fig=m1-01-the-two-ends width=1}
A chain of PET with its two ends in colour. The part between the brackets is there 104 times, and each end is there once.
:::

Why do we leave them out? Look at the sizes. The chain of the example has $104 \times \qty{192.17}{g/mol} = \qty{19986}{g/mol}$ in its units and 18 g/mol at its ends. That is less than one part in a thousand. A density, a melting point or a stiffness does not notice so little.

But do not forget them. Two ends for each chain means that somebody who can count ends can count chains. This is how the length of a chain was first measured, and Chapter 2 tells about it. And in Chapter 4 the ends do all of the work.

## Where does the unit come from? {#sec:btl-where-from}

A chain is made from small molecules, and the unit still shows which ones. There are two ways.

::: figure fig:btl-from-monomer-to-unit {fig=m1-01-from-monomer-to-unit width=1}
Two ways from a small molecule to a unit. Top: the double bond of ethene opens, and nothing leaves. Bottom: an acid with two ends and an alcohol with two ends join, and water leaves at each link.
:::

*A double bond opens.* Ethene is $\ce{CH2=CH2}$. One of the two bonds between the carbon atoms opens and becomes two new bonds, one to the left neighbour and one to the right one. Not one atom is lost. So the unit $\ce{-CH2-CH2}{-}$ has the same formula as ethene, and to go back to the small molecule you close the bond again. Polypropylene, PVC and polystyrene are of this family. The side group hangs where it was: a $\ce{CH3}$, a chlorine atom, a ring.

*Two groups join, and water leaves.* The unit of PET has a part from an acid with two acid groups and a part from an alcohol with two alcohol groups. At each link an ester has formed (@sec:acy-bottle). To go back, put a water molecule on each link: $\ce{OH}$ to the $\ce{C=O}$, and $\ce{H}$ to the oxygen.

The small molecule is called the [[monomer>|monomer]]. Here is an honest snag. In polyethylene the smallest piece that comes back is a single $\ce{-CH2}{-}$. By @def:btl-repeat-unit this would be the repeat unit. Chemists still write $\ce{-CH2-CH2}{-}$, because it shows the ethene from which the chain was made. This book does so too.

::: figure fig:btl-six-units {fig=m1-01-six-units width=1}
The repeat units of six plastics. The two bonds that go on are the ones that the brackets cut.
:::

@fig:btl-six-units has six units. You need not learn them now. Look for what is the same: four of them have a backbone of two carbon atoms and differ only in what hangs on it. That one side group decides whether the chain becomes a bag, a cap, a pipe or a clear cup.

::: example ex:btl-chlorine-in-pvc (More than half is chlorine)
The unit of poly(vinyl chloride) is $\ce{-CH2-CHCl}{-}$. It has the mass $2 \times 12.011 + 3 \times 1.008 + 35.45 = \qty{62.50}{g/mol}$. The share of chlorine is
$$ \frac{\qty{35.45}{g/mol}}{\qty{62.50}{g/mol}} = \qty{0.567}{}. $$
So 57 percent of this plastic did not come from oil. It came from salt. And you see at once why PVC is heavier than water when polypropylene is not: a chlorine atom is heavy for the room that it takes.
:::

## How long is long? {#sec:btl-how-long}

::: example ex:btl-stretched (A thousand units, stretched)
The backbone of polyethylene is a zigzag. Each bond is 0.154 nm long, and two neighbours make an angle of 112°. Along the chain a bond brings you forward by $\qty{0.154}{nm} \times \sin(56°) = \qty{0.128}{nm}$. A unit has two bonds, so it takes 0.255 nm. For a thousand units this is
$$ 1000 \times \qty{0.255}{nm} = \qty{255}{nm}. $$
This is a little more than half of a wave of blue light.
:::

::: figure fig:btl-stretched-to-scale {fig=m1-01-stretched-chain-to-scale width=1}
A stretched chain of a thousand ethene units beside one wave of blue light (470 nm) and a bacterium 2000 nm long. The lengths are to one scale. The chain is drawn far too thick.
:::

A light microscope cannot show such a chain, because it is shorter than the light and only half a nanometre wide. And it never lies stretched. Around each single bond the chain can turn, as you saw with butane in Volume O1. With a thousand bonds it has more shapes than anybody can count, and nearly all of them are knots and loops (@fig:btl-chain-of-ethene).

::: figure fig:btl-chain-of-ethene {fig=m1-01-chain-of-ethene width=1 interactive=btl-chain-of-ethene-turn}
Twelve units of ethene, 24 carbon atoms. Left: stretched. Right: the same molecule after some turns around its bonds. In the moving version you turn it and bend it.
:::

::: figure fig:btl-check-find-the-monomer {fig=m1-01-check-find-the-monomer width=1}
Four units for the first question.
:::

::: check chk:btl-the-unit
1. Find the small molecule or molecules for each unit of @fig:btl-check-find-the-monomer. In which of them did water leave?
2. Somebody puts brackets round $\ce{-CH2-CH2-CH2-CH2}{-}$ and says that this is a unit of polyethylene. Is the chain that he describes wrong? What would you tell him?
3. How many end groups are in one mole of chains with 104 units? How many with 1040 units?
4. Two chains of PET have 50 and 500 units. You leave out the ends. How large is the mistake for each of them, in percent of the mass?
:::
