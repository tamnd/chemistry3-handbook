---
title: Keep the books
---

A shop that counts its money only once a year learns too late in which week it was robbed. A purification is like a shop. In each step something is lost, and mostly it is rubbish, as it should be. But how do you know that it was not T? The solutions all look like water. You need two numbers after each step: how much protein is there, and how much of T.

## How much? Ask the light {#sec:wgh-how-much}

Most proteins have no colour, for our eyes. But two of the twenty side chains swallow light that we cannot see, in the ultraviolet near 280 nm. They are the flat rings of tryptophan and tyrosine. Send light of 280 nm through the solution, and the absorbance tells how many rings are in the way (@eq:sol-beer-lambert).

::: figure fig:wgh-light-280 {fig=b1-13-light-at-280 width=1}
Left, how a protein swallows ultraviolet light: lysozyme with 1 g/L in 1 cm. The curve is computed from the measured curves of the amino acids with flat rings [@omlctryptophan2026]. Right, two bars for the same protein and two for DNA with a tenth of the concentration [@wikipedianucleicacidquantitation2026]. DNA swallows more at 260 nm, and protein more at 280 nm.
:::

How much light does one mole of a protein swallow? You can *count* it. Three numbers were found by comparing 80 proteins whose amount was known [@pace1995]. Each tryptophan gives 5500 L/(mol cm), each tyrosine 1490 and each disulfide bond 125. Tryptophan does most of the work, though it is the rarest of the twenty. A protein without any tryptophan or tyrosine is nearly invisible for this method.

::: example ex:wgh-absorbance (Grams from a dip in the light)
Lysozyme from hen's egg has 6 tryptophans, 3 tyrosines and 4 disulfide bonds, and its mass is 14,305 g/mol. A solution in a cell of 1 cm has an absorbance of 0.80 at 280 nm. How much protein is in a litre?

*Solution.* One mole per litre would have

$$ 6 \times 5500 + 3 \times 1490 + 4 \times 125 = 37{,}970 \ \text{L/(mol cm)}. $$

A solution with 1 g/L has $1/14{,}305$ mol/L, so its absorbance is $37{,}970/14{,}305 = 2.65$. We measured 0.80, and $0.80/2.65 = 0.30$. There is 0.30 g in a litre.

*Check.* An absorbance of 0.80 lets 16 percent of the light through. That is a good place on the scale, neither almost everything nor almost nothing.
:::

There are two traps. The first is DNA. It swallows light at 280 nm too, and a little of it looks like much protein. So one measures twice, at 260 and at 280 nm. In a clean protein solution the second number is the larger one (@fig:wgh-light-280). The second trap is the mixture. In the soup nobody knows which rings belong to whom. For a mixture this method gives an estimate only.

## How much? Ask a dye {#sec:wgh-dye}

The other way is a dye that turns from brown to blue when it sits down on a protein. Its best light moves from 465 to 595 nm [@wikipediabradfordassay2026]. The dye has minus charges, and it holds best to the plus charges of arginine and lysine. So it does not need tryptophan, and a cheap instrument for visible light is enough.

::: figure fig:wgh-dye-line {fig=b1-13-dye-and-line width=0.95}
The dye with a known protein: a line that bends. The open rings are the known amounts and the cross is our sample. A second protein, with fewer plus charges, would give another line. All numbers are invented for this page.
:::

Nobody computes the blue from the formula of the dye. One takes six small tubes with *known* amounts of some cheap protein, looks how blue each one gets, and draws the line (@fig:wgh-dye-line). Then one puts the sample beside them and reads the line backwards. An absorbance of 0.45 belongs to 0.60 g/L.

Look at the upper end. The line bends, because the dye runs out. There a small mistake in the blue makes a large mistake in the grams. If your sample lands up there, do not read it. Dilute it and measure again.

And look at the second line. "0.60 g/L" means "as blue as 0.60 g/L of the *known* protein". Two honest laboratories with two known proteins get two answers. This does no harm as long as you use the same one from the first step to the last.

## How active? Count its work {#sec:wgh-how-active}

Now we know how much protein there is. How much of it is T?

T is an enzyme, and it does one job on one small molecule. No other protein in the soup does this job. So let it work, and count. One *unit* is the amount of enzyme that changes one micromole of its small molecule in a minute, at a temperature and a pH that one writes beside the number [@wikipediaenzymeunit2026]. Our soup has 10,000 units. This number does not say how many milligrams of T there are. But if after a step 8800 units are left, then 88 percent of T is left. For keeping books that is enough.

Divide the two numbers, and you have the most useful one in this chapter.

::: definition def:wgh-specific-activity (Specific activity) {lean="none: a definition"}
The **specific activity** $a$ of a protein solution is its activity, divided by the mass of *all* the protein in it. One writes it in units per milligram. When other proteins leave and the enzyme stays, $a$ rises. When all of the protein is the working enzyme, $a$ has reached its highest value and rises no more.
:::

## The books of our soup {#sec:wgh-books-soup}

::: example ex:wgh-books (Five lines in a book)
This is the soup of @sec:four-sieves again, in the order charge, oil, partner, size. The two measured columns are the first ones. Compute the others for the last step.

| After | protein, mg | activity, units | $a$, units/mg | times purer | yield |
| ----------- | -----: | -----: | -----: | -----: | -----: |
| the soup | 5000 | 10,000 | 2.0 | 1 | 100 % |
| 1 charge | 1657 | 8800 | 5.3 | 2.7 | 88 % |
| 2 oil | 742 | 7740 | 10.4 | 5.2 | 77 % |
| 3 partner | 34.8 | 6810 | 196 | 98 | 68 % |
| 4 size | 20.0 | 6000 | ? | ? | ? |

Table: The books of the purification. The numbers are invented for this page.

*Solution.* The specific activity is $a = 6000/20.0 = 300$ units/mg. It was 2.0 in the soup, so the protein is $300/2.0 = 150$ times purer. The *yield* asks how much of T is still there: $6000/10{,}000 = 60$ percent.

*Check.* In the soup T was 0.6 percent of the protein. A solution that is 150 times purer has $0.6 \times 150 = 90$ percent of T. That is the last row of the table in @sec:wgh-which-order.
:::

::: figure fig:wgh-books {fig=b1-13-books-of-a-purification width=1}
The same books as a picture. Left, the units go down slowly. Right, the units per milligram go up, on a scale on which each line is ten times the one below it. A good step costs little on the left and gains much on the right.
:::

Read the picture as an accountant. Each step costs 12 percent of T, and that is the price. What did we buy? The first two steps made T about 2.7 and 2.0 times purer. The third made it 19 times purer. The last one gave a factor of only 1.5, but it took away what the others could not.

Why not go on with a fifth and a sixth sieve? Because the price is the same each time. Ten steps with 88 percent leave $0.88^{10} = 28$ percent of T. *A short way is better than a perfect one.* And no step gains anything when the neighbours are alike in the property that it asks for.

## When the books do not close {#sec:wgh-books-do-not-close}

The books are most useful on a bad day. Suppose that after a step half of the units are gone. There are three places to look, and they ask for three different things.

- *T ran through.* Then the units are in the tubes that you wanted to pour away. So nobody pours anything away before the units have been counted.
- *T still sits on the beads.* Then the units come when you change the liquid once more.
- *T has lost its fold.* Then it is still there as protein, but it does no work, and no tube has the missing units.

The third case shows itself in $a$. If T gets lost together with others, $a$ can stay as it is or even rise. If T stays in the tube but lies there unfolded, the milligrams stay and the units go, and $a$ *falls*. A step in which $a$ falls is a warning: perhaps too warm, perhaps the wrong pH, perhaps a small helper molecule of T has been washed away.

The units can also go *up* after a step, to 120 percent. Nobody has made new T. Something in the soup had held it back from its work, and the sieve took that away.

::: check chk:keep-the-books
1. Look at @fig:wgh-check-books. Which of the three steps made the enzyme purer by the largest factor? Which one was not worth its price?
2. A protein has no tryptophan and no tyrosine. Which of the two ways to measure its amount can you still use?
3. After a step you have half of the milligrams and all of the units. What happened to $a$?
4. Somebody says: "My yield is 95 percent, so my protein is pure." What is wrong?
:::

::: figure fig:wgh-check-books {fig=b1-13-check-books width=0.95}
For check question 1. Protein and activity at the start and after each of three steps. The numbers are invented for this page.
:::
