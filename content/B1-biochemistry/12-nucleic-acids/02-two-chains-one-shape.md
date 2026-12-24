---
title: Two chains, one shape
---

In 1953 the parts were known, and nobody knew how they lie. Two hints were on the table. One came from counting the bases, and the other from the cross of spots. Each of them says something that the other cannot say. We begin with the bases, for you can draw them.

## Each pair has the same width {#sec:dna-one-width}

A chain of ten letters should hold any ten letters, for otherwise it could not carry a message. But large bases and small bases need different room. If two chains run side by side at a fixed distance, only one kind of pair can be right: *one large base with one small base*.

::: figure fig:dna-two-pairs {fig=b1-12-two-pairs-one-width width=1}
The two pairs, drawn in one frame. A holds T with two hydrogen bonds, and G holds C with three. The bonds to the sugars, at the bottom left and right, are at the same places in both pairs.
:::

::: figure fig:dna-wrong-pairs {fig=b1-12-wrong-pairs width=1}
Three pairs that do not fit the frame. Two large bases are too wide. Two small ones do not reach each other. A with C has the right width, but at the marked place two atoms want to give the same thing.
:::

Size is the first test, and the edge is the second one. A large base can meet C or T. Look at the edges in @fig:dna-two-pairs. A shows *give, take*, and T shows *take, give*. They fit like a plug and a socket. G shows *take, give, give*, and C shows *give, take, take*. They fit too, with one more place. But A with C puts a hydrogen atom in front of a hydrogen atom, and a free pair of electrons in front of another one (@fig:dna-wrong-pairs).

::: definition def:dna-base-pair (Base pair) {lean="none: a definition, with nothing to prove"}
A **base pair** is two flat bases side by side that hold each other with hydrogen bonds: A with T (or U) with two, and G with C with three. The two strands of such a double chain are *complementary*: each letter of one tells the letter of the other.
:::

::: example ex:dna-one-width (The width of twelve pairs)
**Are the pairs of a real helix equally wide?** *The entry 1BNA of the Protein Data Bank has the atoms of a double chain with twelve pairs, from a crystal [@drew1981]. We measure from the carbon 1′ of one sugar to the carbon 1′ of its partner.*

*The numbers.* The twelve widths go from 10.2 to 10.9 Å, with a mean of 10.6 Å. The first pair, C with G, has 10.7 Å, and the fifth, A with T, has 10.4 Å.

*What do they mean?* The narrowest and the widest pair differ by 0.7 Å, half the length of a C-C bond. Two large bases in a row would need about 2 Å more, and two small ones would leave a gap of the same size.

*Check with the hydrogen bonds.* In all twelve pairs the two nitrogen atoms in the middle are 2.70 to 3.09 Å apart. That is the usual length of a hydrogen bond between two nitrogen atoms.
:::

So the ladder has rungs of one length, and any letter can follow any other one. This is the first secret of the molecule. *The shape does not depend on the message.*

## Equal shares {#sec:dna-equal-shares}

The rule of the pairs says something that one can test without any picture. Cut all DNA of a living thing into its letters, and count them.

::: theorem thm:dna-equal-shares (Equal shares) {lean="none: a count of pairs, one line long"}
In a chain of base pairs there are as many A as T, and as many G as C.
:::

::: proof
Each A of one strand stands in front of a T of the other one, and each T in front of an A. So every A belongs to one pair with one T, and no T is left over. The same holds for G and C.
:::

::: figure fig:dna-shares {fig=b1-12-shares-of-four-bases width=1}
The shares of the four bases in six kinds of DNA. In the first five A and T are nearly equal, and so are G and C. The virus in the last row breaks the rule. Data from a paper of 1952, as given in an encyclopaedia.
:::

Erwin Chargaff and his group counted before anybody knew the pairs. In human DNA they found 29.3 percent A and 30.0 percent T, and 20.7 percent G and 20.0 percent C [@wikipediachargaff2026]. In wheat, yeast and maize the two numbers of a pair are close in the same way. And the share of G with C is not the same in all living things. A bacterium of the gut has 51.7 percent, and baker's yeast 35.8 percent. So equal shares do not come from a dull chain that repeats four letters.

The last row of @fig:dna-shares has 24.0 percent A and 31.2 percent T. It is a small virus that attacks only bacteria. Its DNA has *one* strand, so nothing forces the shares to be equal. The rule has an exception, and the exception shows where the rule comes from.

## The two strands run opposite ways {#sec:dna-opposite}

Look at a pair once more, now with the sugars. If one strand goes down the page from 5′ to 3′, the other one goes *up* from 5′ to 3′. Only then do both bases show the right edge to each other. So a partner strand is written backwards. The partner of 5′-CGTTGA-3′ is 5′-TCAACG-3′. Write it in two steps: first the partner letter under each letter, then read the lower row from right to left.

::: figure fig:dna-dodecamer {fig=b1-12-dodecamer-in-space interactive=dodecamer-in-space width=1}
The helix 1BNA with its twelve pairs. The two bands go through the phosphorus atoms, and each bar is a pair, from one sugar to the other. Turn it: from one side you look into the wide groove, and from the other side into the narrow one.
:::

Now build it. Lay the flat pairs on top of each other. A flat base has nothing that holds water on its faces, so the next pair should lie close, at 3.4 Å, the thickness of a flat ring. But the links between the sugars are longer than that. In 1BNA the phosphorus atoms of one strand are 6.3 to 7.1 Å apart. A ladder with rungs at 3.4 Å and rails of 6.7 Å for each rung has too much rail. What does a rail do that is too long? *It goes around.* Each pair is turned a little against the one below, by 36° in the mean of 1BNA. After ten pairs the rail has gone around once.

::: figure fig:dna-grooves {fig=b1-12-grooves-from-above width=1}
One pair of 1BNA seen along the axis. The two sugars do not sit at opposite ends of a line through the axis. So the way around from one to the other is short on one side and long on the other. Turned into a screw, the short side becomes the narrow groove.
:::

The bonds to the two sugars leave the pair on the same side, as @fig:dna-two-pairs and @fig:dna-grooves show. So the two rails do not divide the screw in halves. Along the axis one groove is 22 Å wide, the *major* groove, and the other is 12 Å, the *minor* one [@wikipediadnahelix2026]. Together they make 34 Å, one full turn. At the bottom of each groove lie the edges of the bases. A protein that looks for a word in the DNA mostly reaches into the wide one, because it can see more of the letters there.

This shape, two strands around one axis with the flat pairs inside, is the **double helix**. It is right-handed, like a common wood screw and like the coil of starch in Chapter 10. The front rails go from lower left to upper right. No turn of the page can change that.

## A screw makes a cross {#sec:dna-photo}

Now to the spots. X-rays are light with a wavelength of 0.154 nm here. Each phosphate of the fibre sends a little of the light into all directions. On most of the film the small waves cancel each other. A spot appears only where all of them arrive in step. You know this from the layers of a crystal (@law:brg-bragg). A screw needs three steps more.

*The lines.* A screw looks the same again after each full turn, the height $P$. Take two phosphates that stand one turn above each other. The light that leaves both of them upward at the angle $\mu$ has a longer way from the lower one, by $P\sin\mu$. The two waves are in step when this is a whole number of waves:

$$ P\sin\mu = n\lambda, \qquad n = 0, 1, 2, \dots $$ {#eq:dna-lines}

So the spots lie on level lines, one for each $n$. A *large* turn makes lines that are *close* together.

*The cross.* Look at a spring from the side. You see slanting pieces in two directions, those of the front and those of the back. Each family of parallel pieces sends its light at a right angle to itself. Two families make two rows of spots, and the rows cross.

*The strong spot.* Between two turns there are ten phosphates on each strand, one after each step of the height $h$. The line $n = 10$ has $10\lambda = P\sin\mu$, and this is the same as $\lambda = h\sin\mu$. There all ten steps are in step too, together with the flat bases. So the line for the *step* is strong.

::: example ex:dna-photo (Turn and step from the film)
**On a film at 100 mm from the fibre the first line is 4.5 mm above the middle, and a strong spot sits 50.8 mm above it. What are the turn and the step?** *The wavelength is 0.154 nm. The heights are computed for this page.*

*The angles.* A height $y$ on the film belongs to $\tan\mu = y/100$ mm. For the first line $\mu = 2.58°$, and for the strong spot $\mu = 26.9°$.

*The turn.* $P = \lambda/\sin\mu = 0.154/0.0450 = 3.4$ nm.

*The step.* The strong spot is the first one of the steps, so $h = \lambda/\sin\mu = 0.154/0.4529 = 0.34$ nm.

*Count.* $P/h = 10$: ten steps make one turn, and the strong spot is on the tenth line. *Check.* If the screw had eight steps in a turn, the strong spot would sit on line eight.
:::

::: figure fig:dna-spots {fig=b1-12-spots-from-a-screw interactive=spots-from-a-screw width=1}
A screw on the left and its computed spots on the right. The strong spot is the light of the flat bases, one at each step, and the other spots are the light of the two strands. On the screen you change the height of a step and the number of steps in a turn. A longer turn moves the lines together, and the strong spot stays on the line with the number of the steps.
:::

*The missing line.* And line four? For this one needs *two* strands. The second one is the same screw, moved up by the narrow groove. That is 12 of 34 Å, a little more than a third of a turn. On line $n$ the light of the second strand is late by $n$ times this part of a wave. For $n = 4$ and a shift of three eighths of a turn this is $4 \times 3/8 = 1.5$ waves. Half a wave too much means that crest meets trough. The two strands cancel each other, and the line is empty. So the gap in the picture says two things: *there are two strands, and they are not half a turn apart.*

That is the answer to the question of the first page. But note what the spots do not say. They give the turn, the step and the two strands. They do not show a base pair. The pairs came from paper models, from the known shapes of the bases and from the equal shares. A photograph and a count together made the structure.

In water the screw is a little looser than in the fibre, with 10.4 to 10.5 pairs in a turn [@wikipediadnahelix2026]. In this chapter we take 10.5 pairs, a rise of 0.332 nm for a pair and a width of 2 nm for each length and each number of turns.

::: check chk:dna-other-strand
@fig:dna-other-strand has a strand with eight letters and four strands, A to D, that offer themselves as partners. All are written from 5′ to 3′.

1. Which one fits? Mind the ends.
2. Strand A has the right letter under each letter of the first strand, just as it is printed. Why does it not fit?
3. One of the strands would fit if one letter were another one. Which strand, and which letter?
4. How many hydrogen bonds hold the right pair of strands?
5. The first strand has two A and one T. Does this break the rule of equal shares?
:::

::: figure fig:dna-other-strand {fig=b1-12-check-other-strand width=1}
For @chk:dna-other-strand. The strand is invented.
:::
