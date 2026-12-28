---
title: Stop at a letter
---

Nobody can see a letter of DNA in a glass. A molecule of C and a molecule of T look the same to the eye, and they weigh almost the same. But a *length* can be seen: a gel sorts strands by it. So here is the trick of this whole section. *Turn the letters into lengths.*

## One OH less {#sec:sqc-one-oh-less}

A polymerase adds each new letter to the 3′ end of the growing strand. The OH at this end makes the bond (@sec:rpl-three-phosphates). Now give the enzyme a letter that has no OH there, only an H. Its base is right, its three phosphates are right, and it fits into the pocket. The enzyme takes it and binds it like any other.

Then comes the next letter, and there is nothing to bind it to.

::: figure fig:sqc-one-oh-less {fig=b3-13-one-oh-less width=1}
The end of a growing strand. On the left the usual unit, whose OH can attack the next letter. On the right the stopper, with an H in this place.
:::

This chain is finished for good. We call such a letter a *stopper*. The usual unit has lost one OH against RNA, the one at carbon 2′. The stopper has lost a second one, and so its chemical name is dideoxynucleotide.

A glass with stoppers in place of all letters would be useless, for every chain would end at the first step. So the stoppers must be *rare*. Take a glass with one kind of pattern, a primer, a polymerase and all four usual letters. Add a little of one stopper, say that of G. Now many millions of chains grow along the same pattern. Whenever a chain needs a G, it takes in most cases the usual one and goes on. Once in a while it takes the stopper and ends.

What do you have in the end? Chains that stopped at the first G, others that stopped at the second, at the third, and so on. Each of them ends with a G, and *no chain has stopped anywhere else.*

::: figure fig:sqc-stopped {fig=b3-13-stopped-at-each-letter width=1}
A piece of the gene of insulin after the right primer. In the glass with the stopper of G the chains end at letters 2, 4, 6 and 7, and nowhere between.
:::

## Four lanes make a text {#sec:sqc-ladder}

One glass tells where the G are. Four glasses, each with another stopper, tell all of it. Sort the four mixtures side by side by length, as in @sec:wgh-net. The shortest chain runs farthest down. It ended at the first letter after the primer, and the lane in which it lies says which letter this was. The next stripe up is one letter longer. And so on, rung by rung.

::: figure fig:sqc-ladder {fig=b3-13-ladder-to-text width=1 interactive=ladder-to-text}
Four glasses, four lanes. Read from below: each step up is one letter more. Step through it in the moving figure.
:::

So the rule is short. *From the bottom to the top you read the new strand from 5′ to 3′.* The bottom is the beginning, because the chain grew from there. And the text that you read is that of the new strand. The pattern has the partner letters, in the other direction.

::: definition def:sqc-dna-sequencing (DNA sequencing) {lean="none: a definition, with nothing to prove"}
**DNA sequencing** is any method that finds the order of the letters in a strand of DNA. The method of this section, by chains that stop, is called *Sanger sequencing*.
:::

Frederick Sanger, S. Nicklen and Alan Coulson published it in 1977 and tried it on the text of the phage ΦX174 [@sanger1977]. The stripes were seen because one of the parts was radioactive and blackened a film. Today a dye does this work.

::: figure fig:sqc-check-ladder {fig=b3-13-check-read-the-ladder width=1}
A ladder for you. The primer is the same in all four glasses.
:::

::: check chk:sqc-read-the-ladder
Look at @fig:sqc-check-ladder.

1. Read the text and write its two ends beside it.
2. Which text has the pattern in this place? Write it from 5′ to 3′ too.
3. In one height you see no stripe in any lane. What could have happened there?
4. Somebody forgot the usual G in the glass with the stopper of G. How does this lane look?
:::

## How far does it reach? {#sec:sqc-how-far}

How much stopper is right? Too little, and hardly any chain ends where you look. Too much, and no chain gets far. Put a number on it. Let $p$ be the chance that a chain ends at a letter, and take it as the same for all letters.

::: example ex:sqc-a-ladder-that-reaches (A ladder that reaches)
A chain passes one letter with the chance $1 - p$, and it passes $n$ letters with $(1 - p)^n$.

With $p = 0.002$ the share that passes letter 100 is $0.998^{100} = 0.82$, and letter 500 is passed by $0.998^{500} = 0.37$.

With $p = 0.005$ it is $0.995^{100} = 0.61$ and $0.995^{500} = 0.08$. The first rungs of this ladder are stronger, and the high ones fade away.
:::

::: figure fig:sqc-how-far {fig=b3-13-how-far-it-reaches width=1}
The share of the chains that still grow. Computed for two chances of a stop.
:::

There is a second limit, and it has nothing to do with the stopper. The gel must tell $n$ from $n + 1$. Between 20 and 21 letters the difference is five percent. Between 800 and 801 it is an eighth of a percent. The rungs come closer and closer, and at last they flow into one another. That is why the letters get poor after 700 to 900 [@wikipediasangersequencing2026]. The first 15 to 40 are poor as well, for chains that are hardly longer than the primer do not run as they should.

## Four colours in one lane {#sec:sqc-four-colours}

Four lanes are three too many. Hang a dye of another colour on each of the four stoppers. Then all four can go into *one* glass, and every chain that ends has the colour of its last letter. This was done in 1987 [@prober1987]. The chains run through a net past a lamp and a detector, the short ones first. The eye with the ruler became a machine that writes down a curve.

::: figure fig:sqc-trace {fig=b3-13-trace-in-four-colours width=1}
A trace in four colours, as a machine shows it. Computed for this page from the same text as @fig:sqc-ladder. The colours stand for the letters and are not the colours of the dyes.
:::

In @fig:sqc-trace the first peaks are narrow and stand apart. The last ones are broad and low, and they lean on each other. You see the limit of the last section with your own eyes. This way of reading is still in use where one wants a single place of a single text, and wants to be sure of it [@wikipediasangersequencing2026].

How sure is it? Each peak is the vote of a great crowd of chains. A chain whose polymerase made a mistake somewhere is one voice among many, as in @sec:pcr-copies-with-mistakes. But the crowd must be *one* crowd. When two texts are in the glass that differ in one letter, two peaks stand in the same place. Keep this for problem @exr:sqc-two-peaks.
