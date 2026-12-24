---
title: The chain knows
---

In 1956 Christian Anfinsen and his group in the United States asked who gives a protein its shape. There were two ideas. Perhaps the cell has a mould, or some tool that bends each chain, as a baker shapes a bun. Or perhaps the shape follows from the letters of the chain and the water around it, and nothing else is needed. How would you find out? You would take the shape away, take the cell away, and look.

## A protein with four bridges {#sec:fld-ribonuclease}

*Ribonuclease* cuts RNA into pieces. A cow makes it to digest its food. It is a good protein for this question for three reasons. It is small, with 124 residues. It lives through treatment that ruins other proteins. And its work can be measured: mix it with RNA and see how fast the RNA is cut. A protein with the wrong shape does not cut. So the work tells you about the shape.

It has eight cysteines, and in the native protein they form four S-S bridges: 26 with 84, 40 with 95, 58 with 110, and 65 with 72 (@fig:fld-ribonuclease). Two parts of the chain do the cutting. One is histidine 12 and the other is histidine 119. In the chain they are 107 places apart. In the folded protein two of their nitrogen atoms are 6.3 Å from each other [@wlodawer1988]. If the shape goes, the two lose each other, and the work stops.

::: figure fig:fld-ribonuclease {fig=b1-05-ribonuclease-in-space width=0.95 interactive=ribonuclease-in-space}
Ribonuclease from the file 7RSA. The path of the chain with its four bridges in yellow, and the two histidines that do the cutting.
:::

## Open it, and let it close {#sec:fld-anfinsen}

The group did the following. We tell it as history, and it is no recipe. Follow it in @fig:fld-anfinsen.

*First they opened the protein.* Much urea in the water weakens the holds inside the ball. A second substance, a *thiol*, brings electrons and turns each S-S into two SH. What is left is a loose chain with eight free SH groups. It does no work at all.

*Then they took both substances away.* The chain could now go back from the open state to the native one, and this way is called **folding**. In the air the SH groups slowly close to bridges again. After some hours the protein did its work again, and no test could tell it from the native one [@anfinsen1972].

There was no cell in the glass, and no mould. So the shape came from the chain itself.

But a careful listener could object: perhaps the chain was never fully open. A small rest of the old shape may have been left, and it showed the way. So look at one more experiment, the best of them. *They let the bridges close while the urea was still there.* Now the bridges form, but the chain is loose, and any SH can meet any other.

::: figure fig:fld-anfinsen {fig=b1-05-anfinsen-in-four width=1}
Four states of ribonuclease. Native. Opened, with eight SH groups. Closed in urea, with bridges at random places. Closed in water, with the right bridges.
:::

::: example ex:fld-pairs (How likely is the right set of bridges by chance?)
Eight SH groups close to four bridges, and each SH takes any partner with the same chance. What share of the chains gets the right set?

*Solution.* Take the first cysteine. It has 7 possible partners. The next one that is still free has 5, the next has 3, and the last two have no choice. So there are
$$ 7 \times 5 \times 3 \times 1 = 105 $$
ways. One of them is right, which is $1/105 = 0.95$ percent.

*Check.* Count from the other side. There are $8! = 40{,}320$ orders in which eight cysteines can stand in a row. Read each row as four pairs. The order of the four pairs does not matter ($4! = 24$), and neither does the order inside each pair ($2^4 = 16$). So $40{,}320/(24 \times 16) = 105$.
:::

What did they measure? The protein that had closed in urea did about 1 percent of the work of the native one [@anfinsen1972]. This is the number for pure chance (@fig:fld-pairs, @fig:fld-activity). So the chain had been fully open, and the bridges had formed blindly. The group called this protein *scrambled*.

::: figure fig:fld-pairs {fig=b1-05-hundred-and-five width=1}
Eight cysteines, four bridges. The first one has seven partners to choose from, the next one five, then three, then one. One path in 105 is the native one, with the thick line.
:::

And now the most beautiful part. They took the urea away and added a trace of the thiol. The thiol does not choose the right pairs. It only opens a bridge now and then, so that the two SH groups can choose again. In some hours the scrambled protein turned into the native one, with all its work [@anfinsen1972]. From 104 wrong ways and one right way, *all chains went to the same one*. A wrong bridge can open and close again. A right one sits inside a firm shape, where the thiol hardly reaches it. So the bridges were not leading. They followed.

::: figure fig:fld-activity {fig=b1-05-activity-that-returns width=0.9}
The work of ribonuclease after four treatments, as a share of the native protein. The values are the ones that Anfinsen gives in his lecture. The dashed line is pure chance, 1 in 105.
:::

## What follows, and what does not {#sec:fld-hypothesis}

Anfinsen drew a conclusion that has carried the subject since. The native shape is the one in which the *whole system*, chain and water and ions together, has its lowest Gibbs energy. The letters decide which shape that is. He called it the *thermodynamic hypothesis* [@anfinsen1972], and in 1972 he received a part of the Nobel Prize in Chemistry for this work.

::: law law:fld-sequence-decides (The sequence decides the shape) {lean="none: a rule from experiment"}
For many small proteins the sequence and the surroundings (water, temperature, pH, ions) are enough to fix the native shape. A chain that is brought back into these surroundings folds into it again by itself.
:::

Read the first words again: *for many small proteins*. The experiment has limits, and they teach as much as the result.

- It worked with thin solutions. In a crowd the open chains find each other first, as in the pan.
- It says where the chain ends up, and not how long this takes. In the glass it took hours. The slow step was to find the right bridges. Cells have an enzyme that swaps bridges. With this enzyme in the glass, it was done in less than two minutes [@anfinsen1972].
- Some proteins cannot do it, because they are no longer the chain that once folded. *Insulin* is made as one long chain. It folds, its bridges close, and then a piece in the middle is cut out. Give the finished insulin a chance to swap its bridges, and it gets scrambled [@anfinsen1972]. The missing piece had been needed.
- Large proteins often need helpers that keep the crowd away. They come in @sec:fld-helpers.

None of the four says that the letters are wrong. Each says that the letters need a chance.

::: figure fig:fld-check-shows {fig=b1-05-check-what-it-shows width=0.95}
For the check below. Four sentences about the experiment with ribonuclease.
:::

::: check chk:the-chain-knows
1. Which of the four sentences in @fig:fld-check-shows follow from the experiment? Give a reason for each one that does not.
2. A protein has six cysteines and three bridges. In how many ways can it pair them, and how much of its work would you expect after it has closed in urea?
3. What does the trace of thiol do, and what does it not do?
4. Suppose that the protein which closed in urea had shown 40 percent of the work. What would you say about the open chain?
:::
