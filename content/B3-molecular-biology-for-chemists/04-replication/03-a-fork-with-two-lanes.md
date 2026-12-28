---
title: A fork with two lanes
---

You have an enzyme that adds letters at 3′. You have a long helix with two strands that run opposite ways. Put the two together, and you get into trouble at once. It is a lovely sort of trouble, for you can find its solution with a pencil.

## Open the zip {#sec:rpl-open-the-zip}

The letters are inside the helix. Nobody can read them there, so the strands must come apart. An enzyme called *helicase* sits on one of the strands and runs along it, driven by ATP. It is a wedge. In front of it is a helix, and behind it are two single strands. Small proteins sit down on the bare strands at once, so that they do not close again.

::: definition def:rpl-replication-fork (Replication fork) {lean="none: a definition of a word, with nothing to prove"}
A **replication fork** is the place where the two strands of a helix are parted and both are copied. It moves along the DNA.
:::

*E. coli* has its DNA as one ring. Copying begins at one place, and two forks run away from it, one to the left and one to the right, until they meet on the other side.

::: example ex:rpl-forty-minutes (Forty minutes)
The ring has 4.64 million pairs. Each fork copies $r = 1000$ of them in a second. How long does it take?
$$ t = \frac{\qty{4.64}{} \times 10^6}{2 \times 1000\ \text{s}^{-1}} = \qty{2320}{s} = \qty{38.7}{min} . $$

*And you?* A human cell has two sets of 3.1 billion pairs. With one starting place and this speed, one set would take $3.1 \times 10^9/2000 = 1.55$ million seconds, or 18 days. A cell that divides once a day cannot do it like this. It begins at a great many places at once.
:::

There is a side effect. A helix that is pulled apart has to turn. Each 10.5 pairs are one turn, so in front of a fork the DNA must go round 95 times in a second, like a small electric motor. What this does to the thread, and which enzyme takes the twist out again, belongs to Chapter 3.

## One lane is easy {#sec:rpl-one-lane}

Now draw. Let the fork move to the right. The upper template has its 3′ end at the left and its 5′ end at the right, as you look at it. The new strand on it runs the other way, with its 3′ end at the right. So it grows to the right. The fork goes to the right as well. The polymerase runs behind the helicase and never has to stop.

And the other lane? Its template runs the other way round. The new strand on it has its 3′ end at the *left*. So it can only grow to the left, away from the fork. While the enzyme walks off to the left, the fork opens more and more template behind its back.

What would you do? You cannot build the other way. You can only come back again and again. Wait until some template is open. Begin close to the fork, build to the left until you meet the last piece, let go, come back, and begin anew.

::: figure fig:rpl-fork {fig=b3-04-fork width=1}
A fork that moves to the right. On the upper lane the new strand grows without a break. On the lower lane it is made in pieces, and each piece begins with a primer of RNA. Follow the marks 5′ and 3′: every new strand grows at its 3′ end.
:::

This is what the cell does. The first strand is called the *leading* strand and the other one the *lagging* strand. The pieces have the name of Reiji and Tsuneko Okazaki, who found them in the 1960s [@wikipediaokazaki2026]. In *E. coli* they are 1000 to 2000 letters long [@fijalkowska2012]. In cells with a nucleus they have only 100 to 200 [@wikipediaokazaki2026].

Does the lagging strand lose time? No. The two polymerases of a fork are tied to each other and go along together. The template of the lagging strand hangs out as a loop, and the loop grows and is let go, once for each piece.

## A ring on the thread {#sec:rpl-ring}

A polymerase by itself is a bad runner. It holds the DNA for some letters, slips off and must find the end again. For a good hold you would want a strong grip. But a strong grip does not slide! How do you hold a thread firmly and run along it at the same time?

You put a ring around it. A curtain ring does not grip the rod at all, and yet it cannot fall off.

::: figure fig:rpl-ring {fig=b3-04-ring-on-a-thread width=1}
The ring of *E. coli* on a piece of DNA, from the entry 3BEP. Each bead is one amino acid. Left from the front, right from the side. The two halves of the ring have two shades.
:::

The ring in @fig:rpl-ring has two halves with 366 amino acids each. Its hole is about 3 nm wide, and the helix, 2 nm wide, sits in it with some room and leans by 22 degrees [@georgescu2008]. A second machine opens the ring, lays it around the DNA and lets it snap shut, and it pays with ATP. The polymerase holds on to the ring. In this way it makes over 50,000 letters without falling off [@fijalkowska2012]. That is one percent of the whole DNA in one go.

## Close the seams {#sec:rpl-seams}

The pieces on the lagging strand still need some work. Each begins with RNA, and between one piece and the next the chain is broken.

::: figure fig:rpl-pieces {fig=b3-04-pieces-and-seams width=1}
From pieces to a strand. The RNA of the older piece goes out while DNA goes in from behind. Then only one bond is missing, and a DNA ligase makes it.
:::

A second polymerase comes from behind. In front it cuts out the RNA letter by letter, and at its back it fills in DNA. When it is done, one single bond is missing. There is a 3′ OH group on one side and a 5′ phosphate on the other, and they are neighbours. This last bond is made by an enzyme called DNA ligase. It is the tailor of the cell, and in Chapter 11 you will meet it in a test tube.

::: example ex:rpl-pieces (How many seams?)
With pieces of 2000 letters, how many seams does one copy have? Only the lagging strands have pieces. In each half of the ring one of the two new strands is a lagging one, so together they are as long as the ring once:
$$ \frac{\qty{4.64}{} \times 10^6}{2000} = 2320 . $$
In 2320 seconds this is one seam every second, or one every two seconds at each fork. With pieces of 1000 letters there are twice as many. *All of them must be closed.* A single one that stays open is a break in the text of a daughter.
:::

## Who does what {#sec:rpl-who-does-what}

A list of names is hard to keep in mind. So sort the parts by the *bond* that they work on.

::: figure fig:rpl-who {fig=b3-04-who-does-what width=1}
Six parts of the fork and the bond that each of them opens or makes. The ring makes none, it holds.
:::

Look at the table for a moment. There is only one kind of strong bond in it, the bond from phosphorus to oxygen. It is made at 3′ ends, it is cut in the primers, and it is closed in the seams. The whole fork is one reaction, used at different places.

::: check chk:rpl-ends-of-a-fork
::: figure fig:rpl-check-ends {fig=b3-04-check-the-ends-of-a-fork width=1}
A fork with four ends that have lost their marks. The fork moves to the left this time.
:::

1. Write 5′ or 3′ at the ends a, b, c and d in @fig:rpl-check-ends.
2. Which of the two new strands, the upper or the lower one, is the lagging one?
3. One piece has just been begun. Where is its primer: near the fork or far from it?
:::
