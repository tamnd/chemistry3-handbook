---
title: Six electrons for six atoms
---

The count of bottles says: six equal places. The crystal says: a flat ring. Now take the ruler, and ask it what the lines in the drawing are worth.

## One length, six times {#sec:rng-one-length-six-times}

::: example ex:rng-one-length (What the drawing foretells, and what the ruler finds)
How long are the sides of the ring in benzene?

*What the drawing says.* It has three single bonds and three double bonds. In small molecules a single bond C-C has 154 pm and a double bond C=C has 134 pm [@nistgeometry2022]. So the drawing foretells two lengths, 154 and 134, each three times.

*What the ruler says.* All six sides have 139.7 pm [@nistgeometry2022]. That is **one** length, and it is neither of the two.

*Where does it lie?* The mean of the two lengths is $(154 + 134)/2 = 144$ pm. The real bonds are 4 pm shorter than this mean. So a side of the ring is between a single and a double bond, and nearer to the double one.
:::

If you wrote B in the opening, you were right. If you wrote A, you read the drawing correctly, and it is the drawing that fails.

::: figure fig:rng-ruler {fig=s14-07-ruler-for-carbon width=1}
Five bonds between two carbon atoms on one ruler. Graphite and benzene stand between the single and the double bond. The lengths are from [@nistgeometry2022], and the one of graphite from [@trucano1975].
:::

Is this perhaps true for each ring with such a drawing? No. There is a ring of eight carbon atoms, $\ce{C8H8}$, with four single and four double bonds, one after the other. The ruler finds two lengths there: 147 pm and 134 pm, four times each. This ring is not flat, and its double bonds stay in their places [@nistgeometry2022]. For $\ce{C8H8}$ the drawing says the truth. So benzene is special, and the drawing by itself cannot tell you so. You must measure.

## One molecule, two drawings {#sec:rng-one-molecule-two-drawings}

Three pairs are left for the ring, and there are six places between neighbours. The first drawing gives the pairs to places 1, 3 and 5. The second one gives them to places 2, 4 and 6. Both have eight electrons at each carbon atom. No rule tells you which one is better, because each is the other one, turned by one step.

And that is the way out. The molecule is not one of the two. It is what both have in common, with the three pairs spread over all six places.

::: model mod:rng-two-drawings-one-molecule (Two drawings, one molecule) {lean="none: a rule for reading drawings, with nothing to prove"}
Sometimes you can draw a molecule in two or more ways, and only the places of the electron pairs differ. Then the real molecule is none of the drawings. It is one molecule that stands still between them. A bond that is single in one drawing and double in the other one is something between a single and a double bond, each time you look.

This picture is wrong about the number: it does not say exactly how long such a bond is. And you must know that a molecule is of this kind. $\ce{C8H8}$ can be drawn in two ways too, and yet it is not.
:::

::: informal (In this book we say)
*[Resonance]{.idx}* means that one molecule needs two or more Lewis drawings. The molecule does not jump between them. A double arrow, ↔, stands between the drawings.
:::

::: informal (In this book we say)
*[Delocalization]{.idx}* means that electrons belong to more than two atoms. In benzene six electrons, the three pairs that are left, belong to all six carbon atoms.
:::

In @fig:rng-one-ring you can push the two drawings over each other. Between them stands the ring that was measured. It does not move when you push, and it has only one length.

::: figure fig:rng-one-ring {fig=s14-07-one-ring-two-drawings width=1 interactive=one-ring-two-drawings}
Left and right, the two drawings, with short sides for double bonds and long ones for single bonds. In the middle, the ring as the ruler finds it. The differences are drawn five times too large, or you would not see them.
:::

## Nothing jumps {#sec:rng-nothing-jumps}

Kekulé thought that the double bonds go to and fro. Many people still think so today. The word resonance does not help, because it sounds like a swing.

Look at what the jump would mean. In the first drawing side 1 is short, and in the second one it is long. So with every jump the atoms must move: three sides get longer, and three get shorter. The ring with six equal sides would be only a place that they pass on the way, like the lowest point of a swing.

For benzene it is the other way round. The ring with six equal sides is the place where the atoms rest. To make three sides long and three short, you must do work on the molecule. Think of a bowl with a ball in it. The ball rests at the bottom, and the bottom is the equal ring. Each of the two drawings lies up on the wall, one on the left and one on the right. How do we know? The heat of a reaction tells it: benzene lies far lower than a ring with three separate double bonds would. @sec:lew-prize has the number.

::: figure fig:rng-not-a-jump {fig=s14-07-not-a-jump width=1}
Above, the film with jumps. It is wrong. Below, the film of the real ring: all pictures are alike. A real molecule trembles a little all the time, and both films leave this out.
:::

::: misconception mis:rng-it-flips (It flips from one drawing to the other)
"Half of the time benzene is the first drawing, and half of the time the second." Many students say this. In a study with 180 students in the United States most of them did not understand how the drawings and the real molecule belong together [@xue2020].

Test the sentence with ozone, which you will meet again in a moment. A bond that is 145 pm long for half of the time, and 121 pm for the other half, has a mean of 133 pm. Measured are 127.8 pm. The real bond is 5 pm shorter than this mean. A mixture of the two drawings does not explain that.

A mule helps some people. Its mother is a horse and its father is a donkey. But a mule is not a horse in the morning and a donkey in the afternoon. It is a mule all day. @sec:rng-one-length-six-times has the ruler for benzene.
:::

::: figure fig:rng-jumping {fig=s14-07-misconception-jumping width=1}
What the double arrow does not mean, and what it means.
:::

## The circle {#sec:rng-the-circle}

Where are the six electrons? They are not a wire that runs round the ring. They form a cloud above the ring and a second one below it, like two halves of a bun with the ring between them. The second pair of a double bond has such a cloud too, but only between two atoms. Here it runs all the way round.

::: figure fig:rng-cloud {fig=s14-07-cloud-over-and-under width=1}
The six shared electrons are above and below the flat ring. In the plane of the ring itself there are none of them. The shape of the cloud is drawn by hand.
:::

It is slow work to write two drawings each time. So chemists write one ring with a circle in it. The circle says: six electrons, shared by all.

::: figure fig:rng-circle {fig=s14-07-circle-in-the-ring width=1}
Three ways to write benzene. Each corner is a carbon atom with one H. All three mean the same molecule.
:::

So who was right in the opening? The first and the second person each drew half of the truth. The third drew another molecule. The fourth has the best single picture. But even the circle hides something.

::: pitfall pit:rng-the-circle-does-not-count (The circle does not count)
Lines count electrons, two for each line. A circle does not. In benzene it stands for six. Naphthalene has two rings that share one side, and ten electrons for both of them. If you draw a circle into each ring and read "six" twice, you get twelve, and this is wrong. When you must count, go back to a drawing with lines.
:::

## Ozone again {#sec:rng-ozone-again}

In @sec:shr-one-drawing there was a molecule that did not obey its drawing: ozone, $\ce{O3}$. The drawing has a single bond on one side and a double bond on the other. The ruler finds two equal bonds. Chapter 4 left the case open. Now you can close it.

::: example ex:rng-ozone (Two drawings of ozone)
How many shared pairs has each bond in ozone, and how long should it be?

*Draw both.* The double bond can stand on the left or on the right. No atom moves, only pairs do. So ozone needs two drawings.

*Count the pairs.* In both drawings together, the left bond has $2 + 1 = 3$ pairs. For one drawing that is $3/2 = 1.5$ pairs. The right bond gives the same.

*Foretell.* Both bonds are equally long, and longer than a double and shorter than a single bond. The single bond in hydrogen peroxide has 145 pm [@herberth2021], and the double bond in oxygen has 121 pm.

*Compare.* Measured are 127.8 pm, two times [@nistgeometry2022]. That is between 121 and 145, and again nearer to the double bond.
:::

::: figure fig:rng-ozone {fig=s14-07-ozone-again width=1}
The two drawings of ozone, and the molecule as the ruler finds it. The lone pairs are drawn, because they move too.
:::

Some molecules need three drawings. The carbonate ion, $\ce{CO3^2-}$, is in limestone, in marble and in the shells of snails. One of its three bonds is double, and this can be any of the three. So each bond has $4/3$ pairs, a little more than one. All three are 128.6 pm long in the mineral calcite [@graf1961]. A single bond C-O has 143 pm, and a double one 121 pm [@nistgeometry2022].

::: figure fig:rng-carbonate {fig=s14-07-carbonate-three-drawings width=1}
One ion, three drawings, one length. The brackets with 2− say that the whole ion has two electrons more than its atoms bring.
:::

::: check chk:rng-one-or-more
For which of these do you need more than one drawing: $\ce{SO2}$, $\ce{CO2}$, $\ce{CH2O}$, $\ce{C6H5Cl}$? Try to move a double bond to another place without moving an atom.
:::

## Rings around you {#sec:rng-rings-around-you}

You will not have benzene at home, and that is good. But the ring is everywhere, as a part of larger molecules. It is in paracetamol, which is in many tablets against pain [@wikipediaparacetamol2026]. It is in vanillin, which gives vanilla its smell [@wikipediavanillin2026]. It hangs on every second carbon atom of polystyrene, the plastic of many cups and of white packing foam [@wikipediastyrene2026]. A ring with other atoms around it is another substance, with its own rules. Paracetamol, for example, is safe only in the dose on its leaflet.

::: figure fig:rng-around-you {fig=s14-07-rings-around-you width=1}
Three molecules with the same ring. In each of them there are eight carbon atoms, but in polystyrene eight is the count for one piece of a long chain. Can you find the ring at a glance?
:::

Now let the rings share their sides. Two rings make naphthalene. Many rings make a sheet, and a pile of such sheets is graphite, the grey solid in your pencil. In a sheet each carbon atom has three neighbours, and its fourth electron belongs to the whole sheet. Chapter 11 asks what follows from this.

::: figure fig:rng-to-graphite {fig=s14-07-ring-to-graphite width=1}
One ring, two rings, seven rings, and a piece of the net in graphite. The free lines at its edge go on.
:::

First two atoms shared a pair. Then three atoms in ozone, and six in a ring. How far can this go? In a metal the electrons are shared by the whole piece. That is Chapter 8.
