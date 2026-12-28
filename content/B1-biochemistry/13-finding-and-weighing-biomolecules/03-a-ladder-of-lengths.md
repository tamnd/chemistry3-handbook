---
title: A ladder of lengths
---

Put a hundred people at a start line. You want to sort them by height, and all you may do is let them run. It will not work, because some are fast and some are slow, and height has little to do with it. How could you make the race depend on height and on nothing else? You would have to take away every other difference first.

That is the plan of this section. The runners are proteins, and an electric field makes them run.

## Three things at once {#sec:wgh-three-at-once}

Put a protein into an electric field, and its charge pulls it. In water at pH 7.5 this gives a poor race. T has a plus charge and runs one way. B has a minus charge and runs the other way. E has many charges, but it is large, and the water brakes it. How far a protein gets depends on its charge, its mass and its shape, all at once. From one distance you cannot find three numbers.

So take two of the differences away. First the shape, then the charge.

## Soap makes rods {#sec:wgh-soap}

One common detergent does both. Its name is sodium dodecyl sulfate, SDS. It is a chain of twelve carbon atoms with a minus charge at the end, a relative of the soap in Chapter 2.

::: figure fig:wgh-soap {fig=b1-13-soap-makes-rods width=1}
Left, a folded protein with its own few charges, plus and minus. Right, the same chain with SDS. The oily tails sit along the chain, the fold is gone, and minus charges stand along its whole length.
:::

The oily tails go where the oily side chains are, into the inside of the protein, and the fold opens. This takes a little warmth. Disulfide bonds would hold parts of the chain together, so one opens them too, with a small sulfur compound. What is left is a long chain with detergent all along it.

Now count the charges. About 1.4 g of SDS sits on each gram of protein, and that is about one for every two residues [@wikipediasdspage2026]. T has some 270 residues, so it carries about 140 minus charges from SDS. Its own charges, a handful of plus, drown in them. A chain that is twice as long has twice as many. So the pull *per length* is the same for all proteins, and the force no longer tells one from another.

## A net sorts by length {#sec:wgh-net}

In plain water all these rods would now run at nearly the same speed, and we would have won nothing. The last idea is a net. Let them run through a jelly, a *gel*, that is full of water and of thin threads. A short chain slips through the holes. A long one has to wind its way through and falls back.

Wait, though. In the column of @sec:wgh-size the *large* ones were faster. Why is it the other way round here? Because the column has a street between the beads. Whoever is too large for the tunnels takes the street. The gel has no street. It is one net from wall to wall, and everybody has to go through.

::: definition def:wgh-sds-page (Gel with detergent, SDS-PAGE) {lean="none: a definition"}
In a **gel with detergent** the proteins are unfolded and covered with SDS, and an electric field pulls them through a net of threads. The distance that a chain runs depends nearly only on its *length*. In the laboratory one calls it SDS-PAGE. The last four letters stand for the net and for the electric field.
:::

The proteins cannot be seen while they run. At the end the gel is dyed, often with the blue dye of the last section, and each crowd of equal chains shows as a blue stripe, a *band*.

## Reading the ladder {#sec:wgh-read-ladder}

How far is far? That depends on the gel, the time and the day. So the distance by itself says nothing. Beside the samples runs a mixture of proteins with known masses. It looks like the rungs of a ladder, and that is its name.

::: figure fig:wgh-ladder {fig=b1-13-ladder-line width=1 interactive=gel-runs}
Left, the gel: the ladder L, the soup, and the protein after each of the four sieves. Right, the ladder as a line: distance across, mass up, on a scale of powers of ten. In the reader the bands run while you watch. The gel is computed, for proteins invented for this page.
:::

The unit in the picture is new. Biochemists give the mass of one molecule in *dalton*, Da, and 1 Da is one atomic mass unit. A protein with 26,600 g/mol has 26,600 Da, or 26.6 kDa. The number is the same, and only the name is shorter. We use it in this chapter, because each gel and each file in the world does.

Look at the ladder itself. The rungs of 250, 150 and 100 kDa stand close together at the top. Those of 20, 15 and 10 kDa stand far apart, though they differ by 5 kDa only. What counts is the *ratio*. From 100 to 50 the band moves by 8.6 mm, and from 50 to 25 by 8.6 mm again. A scale on which each halving is one equal step is a logarithm, and on it the rungs lie on a straight line.

::: example ex:wgh-ladder (From millimetres to mass)
On this gel the rung of 50 kDa stands at 26.2 mm and the rung of 25 kDa at 34.8 mm. A band of the soup stands at 34.0 mm. What is its mass?

*Solution.* The logarithms of the rungs are $\log_{10} 50 = 1.699$ and $\log_{10} 25 = 1.398$. The line falls by $0.301$ in $8.6$ mm, which is $0.035$ for each millimetre. Our band stands $7.8$ mm below the rung of 50 kDa. So

$$ \log_{10} M = \qty{1.699}{} - \qty{7.8}{} \times \qty{0.035}{} = \qty{1.426}{}, \qquad M = 10^{\qty{1.426}{}} = \qty{26.7}{} \ \text{kDa}. $$

*Check.* The band stands a little above the rung of 25 kDa, so its mass must be a little more than 25 kDa. It is protein B, for which we have written 26.6 kDa. The last digit comes from the rounded distances.
:::

## How sure is it? {#sec:wgh-how-sure}

A band is about a millimetre thick. Put the ruler one millimetre lower, and the mass is $10^{0.035} = 1.08$ times smaller. So an error of one millimetre is an error of 8 percent. People who use such gels every day expect about 10 percent [@wikipediasdspage2026]. The honest answer to the example is "about 27 kDa", and not 26.7.

There are larger errors, and you can foretell them from the plan itself. The plan was: equal charge for equal length, and all of them rods.

- A protein that carries *sugar chains* binds less detergent on them, and there are many forms of it. Its band is broad, and it stands too high.
- A protein with a great many *plus* charges of its own takes away part of the pull. It stands too high too, and one reads too large a mass. Many *minus* charges can do the same, for they push the detergent away. One group measured this with thirteen pieces of an acid protein: the more acid residues, the larger the error [@guan2015].
- A protein of *several chains* falls apart. Haemoglobin has four chains and 64 kDa, and in the gel it stands near 16 kDa. The gel measures chains and not proteins.

And there is an error that no ruler will find. Look at the last lane, after all four sieves. There is one clean band. In truth there are two proteins in it, much T with 30.0 kDa and a little D with 31.2. Their bands lie half a millimetre apart, and each is a millimetre thick. *One band means one length. It does not mean one protein.*

How would you find D? You need a method that sees 1.2 kDa, or 4 percent. The next section has one that sees a single hydrogen atom in a small piece of a protein.

::: check chk:a-ladder-of-lengths
1. Read the two bands of the sample in @fig:wgh-check-band. Give each mass with an honest number of digits.
2. In a column for size the small proteins come last. In a gel they are the first. Why?
3. A protein has two chains of 25 kDa each, held together by one disulfide bond. Where is its band if one opens this bond, and where if one does not?
4. The gel shows a single band. What do you know, and what do you not know?
:::

::: figure fig:wgh-check-band {fig=b1-13-check-read-band width=0.75}
For check question 1. The ladder, with its masses in kDa, and one sample. Computed for this page.
:::
