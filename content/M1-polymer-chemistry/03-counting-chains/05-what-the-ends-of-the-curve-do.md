---
title: What the Ends of the Curve Do
---

The top of the hill is easy to measure. The detector sees a lot of polymer there, and the calibration has many known substances near it. The ends are the hard part. They are low and thin, and they fade into the noise. And just the ends decide the averages.

## Half of the chains are hardly there {#sec:avg-half-the-chains}

Put your finger on the axis of @fig:avg-curve at $\log M = 4.014$. To the left of it lie the chains with less than 10,300 g/mol. They have 15 percent of the mass. How many of the *chains* are they?

::: figure fig:avg-half {fig=m1-03-half-the-chains-little-mass width=1}
The same crowd, sorted by length, counted once by mass and once by number. The light chains to the left of the mark have 15 percent of the mass, and they are 52 percent of the chains. Computed from the measured table.
:::

More than half (@fig:avg-half)! If you pulled one chain out of the bottle, the odds are even that it would be one of these short ones. On the hill they are a gentle slope at the left that nobody looks at.

At the other end it is the other way round. The chains above 145,000 g/mol have 6 percent of the mass. As a part of all *chains* they are 5 in 1000. You pull two hundred chains and see one. But they give 31 percent of the mass average.

So the number average hangs on the left foot of the hill, and the mass average on the right one. Neither of them hangs on the top.

## One percent of dirt {#sec:avg-dirt}

Now let us be careless in the laboratory. Something gets into the sample, just one percent of its mass.

::: example ex:avg-one-percent (Short dirt and long dirt)
The clean sample has $M_\mathrm{n} = 18{,}310$ and $M_\mathrm{w} = 53{,}070$ g/mol. We use @eq:avg-mix.

*Dirt with 1000 g/mol.* The sum of the inverses is $0.99/18{,}310 + 0.01/1000 = 5.41\times10^{-5} + 1.00\times10^{-5} = 6.41\times10^{-5}$ mol/g. So $M_\mathrm{n} = 15{,}600$ g/mol. The mass average is $0.99 \times 53{,}070 + 0.01 \times 1000 = 52{,}500$ g/mol.

*Dirt with 1,000,000 g/mol.* The sum of the inverses is $5.41\times10^{-5} + 0.00001\times10^{-3} = 5.41\times10^{-5}$ mol/g, and $M_\mathrm{n} = 18{,}500$ g/mol. The mass average is $0.99 \times 53{,}070 + 0.01 \times 1{,}000{,}000 = 62{,}500$ g/mol.
:::

::: figure fig:avg-dirt {fig=m1-03-one-percent-of-dirt width=0.95}
One percent of the mass is replaced by tiny or by giant chains. Each dirt hurts one of the averages and leaves the other nearly in peace. Computed.
:::

The short dirt takes 15 percent from the number average and 1 percent from the mass average. The long dirt adds 18 percent to the mass average and 1 percent to the number average (@fig:avg-dirt). So the two averages are two noses. One smells the small stuff, the other the big stuff. *If you want to know what went wrong with a sample, compare both with the old values.*

This is also why you should never trust a single average for a long life. Chapter 14 cuts chains. There the number average falls with every cut, and the strength of a plastic hangs mostly on the long chains, which the number average does not see.

## Where does the hill end? {#sec:avg-baseline}

Look at the left foot of the recorder trace. The hill gets lower and lower and goes over into a line that trembles a little. Where is the last chain? Somebody has to draw a *baseline* under the hill and say: here it ends.

In the table of the certificate the chains below 1750 g/mol have 0.475 percent of the mass. Suppose that another person had drawn the baseline a hair higher, and these chains had vanished under it. What would she report? A mass average of 50,200 in place of 50,000. And a number average of 17,800 in place of 16,800 (@fig:avg-noise). Half a percent of the mass, one stroke of a pencil, and $M_\mathrm{n}$ moves by 1000 g/mol!

::: figure fig:avg-noise {fig=m1-03-noise-in-the-tail width=1}
The left foot of the hill, enlarged. If the baseline swallows the chains below 1750 g/mol, then the number average rises by 1000 g/mol. The strips are computed from the measured table, and the trembling line is drawn.
:::

This trouble belongs to every number average from a gel. The osmometer has the same trouble on the other side of the bench. Short chains leak through its wall and are not counted, so its number comes out too high as well. The certificate of the polystyrene SRM 706 says it openly. It gives 136,500 g/mol from the osmotic pressure and adds that the true number average "is not likely to exceed this value" [@nbs706].

## How good is the good number? {#sec:avg-light-against-gel}

The bottle of polyethylene was measured by light and by gel. The light gave 52,000 with a standard deviation of 2000. The gel gave 53,070 with 620. The distance is 1070, half of what the two scatters allow together (@fig:avg-light-gel). They agree.

::: figure fig:avg-light-gel {fig=m1-03-light-against-gel width=0.95}
The mass average of one bottle by two methods, and of another bottle by two methods. The bars show one standard deviation of the mean on each side. Measured, from the certificates of SRM 1475 and SRM 706.
:::

How glad should we be? Think of @sec:avg-calibration. The gel got its masses from fractions, and the fractions got theirs from light and osmotic pressure. So the two numbers are cousins. If the light of that laboratory had been wrong by 5 percent for all samples, the gel would have been wrong with it, and the two would still agree. The authors know this. They write that their errors come mostly from the light and the osmotic pressure of the fractions, and that a statement on the absolute accuracy is "impossible at this time" [@ross1972]. I like this sentence. It stands in a paper that made a standard.

The other bottle shows what such a statement can hide. For SRM 706 two methods of different kinds gave 257,800 and 288,100. The scatter of each is small, and the distance is three times what the scatters allow. At least one of them is off by more than it knows. *A small scatter says that you can repeat your number. It does not say that the number is right* (@sec:std-not-promise).

So how do you report a molar mass? Say which average it is. Say which method gave it, and with which calibration. Give two or three digits and the scatter. A buyer who gets these four things can work with your number. A buyer who gets "molar mass 53,070" has got nothing.

::: check chk:avg-whom-does-it-hurt
Three things happen to a sample. Say for each which average moves more, and in which direction.

1. The sample still has a little solvent in it, and nobody noticed.
2. The solution goes through a filter with fine holes, and the longest coils stay in the filter.
3. In the hot store one chain in five breaks, each just in its middle, and the short ones as often as the long ones.
:::
