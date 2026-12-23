---
title: Back from the mean
---

The wall gives you the mean. Suppose that you know the masses of the two isotopes as well. Can you find out how many atoms of each kind there are, without any machine?

You can. The seesaw works in both directions. If you know where the foot stands, you know how the heaps must be.

## How far along the road {#sec:iso-road}

Copper has two isotopes, with 62.930 u and 64.928 u. The wall says 63.546. In @fig:iso-copper-back the two masses are the ends of a road, and the mean is a flag on it.

::: figure fig:iso-copper-back {fig=s13-04-copper-back width=1}
The road from copper-63 to copper-65. The flag has gone 0.616 u of 1.998 u.
:::

Start with light atoms only. The flag stands at the left end. Each heavy atom that comes in moves it to the right. When all atoms are heavy, the flag is at the right end. So the place of the flag tells the share of the heavy isotope.

::: example ex:iso-copper-back (The share of copper-65)
The flag has gone
$$ \qty{63.546}{} - \qty{62.930}{} = \qty{0.616}{} $$
and the whole road is
$$ \qty{64.928}{} - \qty{62.930}{} = \qty{1.998}{}. $$
So the share of the heavy isotope is
$$ x_2 = \frac{\qty{0.616}{}}{\qty{1.998}{}} = \qty{0.308}{}. $$
That is 30.8 percent. The rest, 69.2 percent, is copper-63.

*Does it fit?* The measured shares are 69.15 and 30.85 percent [@iaealivechart2026]. Put them into @eq:iso-weighted-mean, and you get 63.546 again.
:::

Here the true masses matter. With the whole numbers 63 and 65 the same copper would have the mean 63.62 and not 63.55. If you go back from 63.546 with whole numbers, you find 27.3 percent and not 30.8. A small difference in the masses becomes a large one in the share.

## Three isotopes, and the way back is lost {#sec:iso-many-mixtures}

Now try magnesium. It has three isotopes with nearly 24, 25 and 26 u, and the wall says 24.305. @fig:iso-mix-to-match shows three mixtures. All three have this mean.

::: figure fig:iso-mix-to-match {fig=s13-04-mix-to-match width=1 interactive=mix-to-match}
Three mixtures of the isotopes of magnesium with one and the same mean. The numbers are shares in percent. Only (b) is the magnesium of nature.
:::

One number cannot tell you two unknown shares. Take one atom from each end and put two into the middle. The mean hardly moves. So the wall does not know which mixture it is. For three isotopes or more you need the spectrum.

The way forward always works: from the shares to the mean, there is one answer. The way back works with two isotopes only.

::: lean law:iso-weighted-mean
**A computer checked this.** Lean checked the way back. With two isotopes of different mass, no two mixtures have the same mean. With three such isotopes, all of them present, there is always another mixture with the same mean.
:::

## Two atoms joined {#sec:iso-chlorine-molecule}

Chlorine gas is made of molecules $\ce{Cl2}$. The small 2 says that two atoms are joined. Which masses do these pairs have, and how many are there of each?

::: example ex:iso-chlorine-molecule (Three peaks from two isotopes)
Take two atoms, one after the other. The first one is light with a share of 0.758. The second one is light with the same share, whatever the first one was. So both are light in
$$ \qty{0.758}{} \times \qty{0.758}{} = \qty{0.575}{} $$
of all pairs. In the same way both are heavy in $0.242 \times 0.242 = 0.059$ of the pairs. One of each sort can come about in two ways, light and heavy or heavy and light:
$$ 2 \times \qty{0.758}{} \times \qty{0.242}{} = \qty{0.367}{}. $$
So the spectrum of $\ce{Cl2}$ has three peaks, at 70, 72 and 74 u, with 57.5, 36.7 and 5.9 percent.
:::

@fig:iso-chlorine-pairs shows the products as fields of a square. The large field is the pair of two light atoms. The peak at 72 comes from two fields.

::: figure fig:iso-chlorine-pairs {fig=s13-04-chlorine-pairs width=1}
The pairs of chlorine as parts of a square, and their three peaks.
:::

This is a second proof that the number on the wall is a mean. If all chlorine atoms had 35.45 u, all pairs would have 70.90 u, and there would be one peak.

## Lead from two mines {#sec:iso-two-leads}

So far we have spoken as if the shares were the same everywhere. For most elements this is nearly true. For lead it is not.

In 1914 the laboratory of Theodore Richards at Harvard weighed two kinds of lead. Ordinary lead gave 207.2. Lead from a Bohemian ore of uranium gave 206.6 [@richards1919]. Almost at the same time Stefanie Horovitz and Otto Hönigschmid found such a difference too. Both kinds were pure lead, and both were weighed with care. How can one element have two numbers?

@fig:iso-lead-from-two-mines shows the answer. On the left are the shares in the ore of a mine in Idaho [@usgsbelt1984]. On the right there is more lead-206, and so the foot of the seesaw stands farther to the left.

::: figure fig:iso-lead-from-two-mines {fig=s13-04-lead-from-two-mines width=1}
Two kinds of lead. The bars on the left are measured. On the right only the mean was measured, and the bars are one mixture that has this mean. We computed it.
:::

Where does the extra lead-206 come from? Uranium changes into it, slowly, over billions of years. Chapter 12 tells how.

## The last figure {#sec:iso-last-figure}

Now look at the table on the wall once more. Gold has 196.97 or even more figures. Lead has only 207.2. Did somebody weigh the lead badly?

No. Each number has as many figures as nature allows. @fig:iso-last-figure compares four elements. The band says how far the mean can move from one natural sample to the next [@ciaaw2026].

::: figure fig:iso-last-figure {fig=s13-04-last-figure width=1}
Four numbers of the table and the width of their band. The number of figures follows from the band.
:::

Gold has one isotope. There is nothing to mix, so the number is the mass of each gold atom, and it can have many figures. Chlorine has two, and their shares differ a little from place to place. The mean lies between 35.446 and 35.457, and the wall prints 35.45. For lead the band goes from 206.14 to 207.94. Even the 2 after the point is right only for common lead. In some rocks the mean is a whole unit away.

So what is the 35.45? It is the mean mass of the chlorine atoms that you meet on Earth, compared with one twelfth of a carbon-12 atom. It is true for a crowd and for no single atom. And with two known masses it even tells you the crowd: about 76 light ones and 24 heavy ones in a hundred.

::: check chk:back-from-the-mean
1. An element has two isotopes with 20.0 u and 22.0 u. The mean is 20.5 u. What is the share of the heavy isotope?
2. Why does the same way not work for magnesium?
3. For aluminium the wall can print many figures, 26.982 and more. What do you conclude about its isotopes?
:::
