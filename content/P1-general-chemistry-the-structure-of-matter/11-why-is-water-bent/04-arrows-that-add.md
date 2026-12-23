---
title: Arrows that add
---

Oxygen holds electrons more strongly than carbon does, and more strongly than hydrogen does. So both bonds of carbon dioxide are polar, and so are both bonds of water. You would expect that both molecules have a positive and a negative side. Now measure it. For water you find a strong effect. For carbon dioxide you find nothing, zero [@nelson1967]. How can two polar bonds make nothing?

You need a way to add bonds. First, one bond.

## One bond, one arrow

@fig:sha-bond-arrow shows hydrogen chloride, $\ce{HCl}$. The two atoms share a pair, but the pair is nearer to the chlorine. This end is a little negative, $\delta^-$, and the hydrogen end a little positive, $\delta^+$. You can replace the whole cloud by two small charges, and the two charges by one arrow.

::: figure fig:sha-bond-arrow {fig=p1-11-bond-arrow width=0.85}
From a cloud to an arrow. (a) The electrons of hydrogen chloride lie more on the side of the chlorine. (b) Two charges do the same work, and one arrow holds both facts: how much, and which way.
:::

::: definition def:sha-dipole (Dipole moment) {lean="none: a definition of physics, with units"}
Two charges $+q$ and $-q$ at the distance $d$ have the **dipole moment**
<!-- chb:allow U003 q is a charge here; in the table of symbols of this volume the letter q has another meaning -->
$$ \mu = q\,d. $$ {#eq:sha-dipole}
It is an arrow, and it points from the negative to the positive charge. For a whole molecule it is the sum of the arrows of all its parts.
:::

The unit would be coulomb times metre, and for a molecule that gives tiny numbers. So chemists use the *debye*, with the sign D. One debye is $\qty{3.33564e-30}{C m}$.

::: example ex:sha-hcl (Where the 4.803 comes from)
In @sec:bon-share you compared each measured value with 4.803 D for one whole charge over 100 pm. Now you can compute this number:
$$ \frac{\const[4]{e} \times \qty{100e-12}{m}}{\qty{3.33564e-30}{C m}} = \qty{4.803}{}. $$
Go the other way for hydrogen chloride. Its nuclei are 127.5 pm apart, and it has 1.08 D [@nelson1967]. The charge at each end is
$$ \frac{\qty{1.08}{} \times \qty{3.33564e-30}{C m}}{\qty{127.5e-12}{m}} = \qty{2.83e-20}{C}, $$
and this is 0.18 of the charge of an electron. The bond behaves as if 18 % of an electron had moved.
:::

"As if" is meant literally. No piece of an electron sits on the chlorine. The cloud is lopsided, and the number says how much.

::: pitfall pit:sha-arrow (Two directions for one arrow)
In many books of chemistry you will meet the opposite arrow. It points to the *negative* end and has a small cross at the positive end. It shows where the electrons went. The arrow of physics, and of this book, points to the positive end. Before you use a drawing, look which one it has. The size and the angles are the same in both.
:::

## Two bonds, two arrows

Now add. Put the second arrow at the tip of the first, and draw the sum from the start to the end. In @fig:sha-co2-against-water you see why the shape decides.

::: figure fig:sha-co2-against-water {fig=p1-11-co2-against-water width=0.85}
Each thin arrow belongs to one bond and points to its positive end. (a) The two arrows of carbon dioxide point against each other. (b) The two arrows of water share a direction, and the thick arrow is their sum.
:::

In carbon dioxide the two arrows are equally long and point against each other. The sum is zero, and it does not matter how long they are. In water they make an angle of 104.5°. The parts to the left and to the right cancel, and the parts down the middle add. Bend a molecule yourself in @fig:sha-arrows-that-cancel and watch the sum grow.

::: figure fig:sha-arrows-that-cancel {fig=p1-11-arrows-that-cancel width=1 interactive=arrows-that-cancel}
One molecule $\ce{AX2}$ with three bends. Each bond has an arrow of 1.51 D. Below, the two arrows stand tip to tail, and the thick arrow is their sum.
:::

You can also go backwards, from the measured sum to the arrow of one bond.

::: derivation der:sha-water-bond (The arrow of one O-H bond) {lean="none: one cosine and one division, with measured numbers"}
The measured dipole moment of water is 1.85 D [@nelson1967], and the angle between the bonds is 104.48°.

1. *The middle.* The two bonds are alike, so their arrows have the same length $\mu_1$. The sum lies on the line that cuts the angle in half. Each bond makes $104.48°/2 = 52.24°$ with this line.
2. *One part.* Along the line each arrow gives $\mu_1 \cos 52.24°$. Across it the two parts cancel.
3. *The sum.* So $2\,\mu_1 \cos 52.24° = 1.85$ D. The cosine of 52.24° is 0.6124, and
$$ \frac{\qty{1.85}{}}{2 \times \qty{0.6124}{}} = \qty{1.51}{}, $$
so $\mu_1$ is 1.51 D.
4. *A test with a limit.* If the angle were 180°, the cosine would be 0, and the sum would be zero for any $\mu_1$. That is carbon dioxide.
:::

How large is this arrow? The O-H bond is 95.8 pm long. A whole electron moved over this distance would make 4.60 D. So the bond behaves as if a third of an electron had moved, 1.51 of 4.60. That is much more than in HCl.

Here is the word for all this. A **polar molecule** is a molecule with a dipole moment that is not zero. Polar bonds are needed for it in most cases, but they are not enough. To decide, go through three steps:

1. Find the shape with the groups of the last three sections.
2. Draw an arrow for each polar bond, from the negative to the positive atom.
3. Add them. If all the outer atoms are alike and stand as in the top row of @fig:sha-shape-gallery, the arrows cancel. If one place has another atom or a lone pair, they usually do not.

$\ce{BF3}$, $\ce{CCl4}$ and $\ce{SF6}$ have polar bonds and a dipole moment of zero. $\ce{NH3}$ and $\ce{CHCl3}$ are polar. Watch the word *usually* in step 3: in $\ce{XeF4}$ the two lone pairs stand across from each other, and everything cancels again.

## A riddle with fluorine

Fluorine pulls electrons harder than any other element. So nitrogen trifluoride, $\ce{NF3}$, should be far more polar than ammonia. Both are low pyramids. The measured values are 0.235 D for $\ce{NF3}$ and 1.47 D for $\ce{NH3}$ [@nelson1967]. It is the other way round, by a factor of six. @fig:sha-nf3-against-nh3 has the reason. Find it before you read on.

::: figure fig:sha-nf3-against-nh3 {fig=p1-11-nf3-against-nh3 width=0.85}
Two pyramids with a lone pair on top. The thin arrows belong to the bonds, the thick one to the lone pair. The lengths of the arrows are not to scale.
:::

A lone pair is a negative charge out on one side of the nucleus, so it has an arrow of its own. This arrow points from the lone pair toward the nucleus, down in the figure. In ammonia the nitrogen is the negative end of each bond. The three arrows of the bonds point down too, and all four help each other. In nitrogen trifluoride the fluorine is the negative end. The arrows of the bonds point up, against the lone pair, and little is left.

This also tells you how to read the 1.51 D of water. The lone pairs of oxygen are in this number as well. A measurement gives you the sum for the whole molecule. How we divide it among bonds and lone pairs is our bookkeeping.

## Do equal bonds have equal arrows?

Replace the H of methane by Cl, one after the other. Each time you add an arrow for the new bond. If it always has the same length, one measurement is enough to predict the rest.

::: example ex:sha-chloromethanes (Four Cl, one arrow)
Chloromethane, $\ce{CH3Cl}$, has 1.87 D. Take this as the arrow for one Cl in place of an H.

*Two Cl.* The arrows make the tetrahedral angle, so each has half of 109.47° to the middle line. The cosine of this half is 0.5774. In debye the sum is
$$ 2 \times \qty{1.87}{} \times \qty{0.5774}{} = \qty{2.16}{}. $$
*Three Cl.* Four equal arrows to the corners of a tetrahedron have the sum zero. So three of them give the fourth one, turned round: 1.87 D.

*Four Cl.* Zero.
:::

Now measure. @fig:sha-chloromethanes shows what comes out.

::: figure fig:sha-chloromethanes {fig=p1-11-chloromethanes width=0.85}
Methane with zero to four Cl. The dashed line follows from equal arrows, and the full line from the measured dipole moments [@nelson1967].
:::

The ends are right, and the middle is too high: 1.60 D and 1.01 D in place of 2.16 D and 1.87 D. So the arrows are not equal. Several Cl pull on the electrons of the same carbon, and each of them gets less. Arrows tell you with certainty when a sum is zero. For the size of a sum that is not zero they are only a first guess.

## What a polar molecule feels

In a laboratory a gas stands between two metal plates that are joined to a battery, as in @fig:sha-in-an-electric-field. A polar molecule feels a force on each end, and the two forces turn it. Its positive end turns toward the negative plate. This is also how you can measure a dipole moment: the turned molecules change the charge that the plates take up [@nelson1967, section 5].

::: figure fig:sha-in-an-electric-field {fig=p1-11-in-an-electric-field width=0.85}
Water molecules between two plates. The angles come from a computer with random numbers. The picture on the right is far too neat: in a real gas you would not see any order.
:::

How neat is it in truth? Take a strong field, a million volts for each metre. The energy that it offers to a water molecule is
$$ \mu E = \qty{6.17e-30}{C m} \times \qty{1e6}{V/m} = \qty{6.17e-24}{J}. $$
The kicks of the other molecules have an energy of about $k_{\mathrm B} T = \qty{4.1e-21}{J}$ at room temperature. That is nearly 700 times as much. So the field only gives the molecules a faint preference, and @fig:sha-in-an-electric-field exaggerates on purpose.

A neighbour does better than a pair of plates. In a drop of water each molecule has a cube of about 0.31 nm for itself, so the next one is close, and at this distance its charges pull hard. The positive side of one molecule turns to the negative side of the next, as in @fig:sha-three-views-water. This holds the drop together. Straight molecules of $\ce{CO2}$ have no such sides. They pull on each other much less, and at room temperature they fly apart as a gas. Chapter 14 is about this pull.

::: figure fig:sha-three-views-water {fig=p1-11-three-views-water width=1}
A drop of water in three views. The drop hangs together because each molecule has two different sides.
:::

::: check chk:arrows-that-add
1. Which of these molecules are polar: $\ce{CS2}$, $\ce{H2CO}$, $\ce{BF3}$, $\ce{CH2Cl2}$, $\ce{SF4}$?
2. What is the sum of two arrows of 1.51 D when the angle between them is 90°?
3. A student says: "$\ce{CCl4}$ has four polar bonds, so it must be strongly polar." Which step is missing?
4. Carbon dioxide has a dipole moment of zero. Can you find the arrow of one $\ce{C=O}$ bond from this measurement?
:::
