---
title: The price of a wrong letter
---

The hydrogen bonds choose the partner. So much we have said, and now we ask how *well* they choose. Nobody is perfect, and a wrong pair is not forbidden. It only costs something. How much it costs decides how often it happens, and this one thought carries half of this volume.

## What does a wrong pair look like? {#sec:dhm-wrong-pairs}

::: definition def:dhm-mismatch (Base mismatch) {lean="none: a definition, with nothing to prove"}
A **mismatch**, or a wrong pair, is a place in a double helix where the two bases that stand opposite each other are not A with T and not G with C.
:::

::: figure fig:dhm-right-and-wrong {fig=b3-02-right-and-wrong-pairs width=1}
Two right pairs and two wrong ones, drawn into the same frame. G with T has two hydrogen bonds, as A with T has. But the two bases must slide against each other to make them, and the pair leaves the frame. A with C is drawn as it is in neutral water, with one bond.
:::

Take G and T. Their edges do not fit as they are. If T moves a little into the big groove and G into the small one, two good hydrogen bonds are made (@fig:dhm-right-and-wrong). So a pair of G with T has as many hydrogen bonds as a pair of A with T. If the bonds were all, nobody could tell the two apart. What is wrong is the *place* of the sugars. The right pairs all have the same width and the same angles (@sec:dna-one-width). This one does not. The backbone must bend a little, and the plates above and below lie badly on it.

This is why the price is not a fixed number. It depends on the neighbours. In a good place a pair of G with T still *holds* a little, and in a bad place it pushes. The best and the worst place differ by 8.8 kJ/mol [@allawi1997]. For A with C, at pH 7, all places are bad [@allawi1998ac]. What matters for us is the difference to the *right* pair at the same place. We call it $\Delta\Delta G$, the difference of two differences. For one wrong pair inside a helix it is about 8 to 24 kJ/mol. A group that measured many of them gives 10.5 kJ/mol as a typical value [@hooyberghs2009].

At the *end* of a strand it is another story. There the wrong pair has only one neighbour, and nobody forces it into the frame. There a wrong pair costs only 0.8 to 1.7 kJ/mol more than the right one [@petruska1988]. Keep this in mind for Chapter 4. An enzyme that copies DNA always works at the end of a strand.

## One wrong of twenty {#sec:dhm-one-wrong-of-twenty}

Now to your prediction. Twenty pairs, one of them wrong, in the middle. In 0.05 mol/L of salt the helix of the first page melts at 57.2 °C.

The wrong pair makes the enthalpy less negative and the entropy too. For a quick answer put the whole price at $T_\mathrm{m}$ into the formula. The condition for melting was that a sum is zero, and now $\Delta\Delta G$ must be paid by a lower temperature. Each degree is worth $\Delta S$, with the term of the strands, 1955 J/(mol K):

$$ \Delta T_\mathrm{m} \approx -\frac{\Delta\Delta G}{|\Delta S|} = -\frac{\qty{10500}{}}{1955} = -\qty{5.4}{}\ \text{K} . $$ {#eq:dhm-tm-shift}

With 8 kJ/mol it is −4.1 degrees, and with 24 it is −12.3. So the best of the four answers is *about 5 degrees*. If you wrote 1, you may have thought that one of twenty is little. If you wrote 50, you may have thought that a wrong pair cuts the helix in two. It does neither. But 5 degrees are enough to see it. In a longer helix the same mistake makes less difference, for there are more right pairs to share the bill.

## From a price to a share {#sec:dhm-share-of-errors}

Now turn the question round. Let a place be open, and let two letters compete for it, the right one and one wrong one. Both are there in the same amount, and both come and go until there is equilibrium. How often will the wrong one sit in the place?

You have the tool. The ratio of the two states is $\mathrm{e}^{-\Delta\Delta G/RT}$, as for any two states of different Gibbs energy. The share of the wrong one among both is

$$ f = \frac{1}{1 + \mathrm{e}^{\Delta\Delta G/RT}} \approx \mathrm{e}^{-\Delta\Delta G/RT} \quad\text{for a small } f . $$ {#eq:dhm-share-of-errors}

::: example ex:dhm-one-in-a-hundred (One in a hundred)
**What must a wrong pair cost at 37 °C, so that only one place in 100 is wrong? And one in 1000? And one in 100,000?** *Turn the formula round:* $\Delta\Delta G = RT \ln(1/f)$, *with* $RT = 2.579$ *kJ/mol.*

*One in 100:* $2.579 \times \ln 100 = 2.579 \times 4.605 = 11.9$ kJ/mol.

*One in 1000:* $2.579 \times 6.908 = 17.8$ kJ/mol.

*One in 100,000:* $2.579 \times 11.513 = 29.7$ kJ/mol.

*The rule in it.* Each factor of ten costs the same, 5.9 kJ/mol.

*Now the other way.* A typical wrong pair inside a helix costs 10.5 kJ/mol. This gives $f = \mathrm{e}^{-10.5/2.579} = 0.017$, or one in 59. The cheapest ones, with 8 kJ/mol, give one in 22, and the dearest ones, with 24 kJ/mol, one in 11,000. And at the end of a strand, with 1.7 kJ/mol, the wrong letter sits there in *one of three* cases.
:::

::: figure fig:dhm-price-and-share {fig=b3-02-price-and-share interactive=slide-the-price width=1}
The share of errors against the price of the wrong pair, on a logarithmic axis. The band shows what a wrong pair inside a helix costs. The mark at the bottom is what a cell of *E. coli* reaches. On the screen you change the price and watch 200 places being filled.
:::

Now look at @fig:dhm-price-and-share and think of a text with a few million letters. One error in 59 letters makes it useless after one copy. A cell of *E. coli* has 4.6 million pairs, and it makes one lasting error in about 1000 generations [@niccum2018]. This is far less than one in a thousand million letters. To get even that from pairing in equilibrium, a wrong pair would have to cost 53 kJ/mol. No wrong pair does.

So *the pairing cannot explain the copy*. It is a good beginning and nothing more. There must be something else that looks at a pair and asks more than "is it bound?". You can already guess what it could look at: the frame. A right pair has the right width, and an enzyme with a narrow pocket can feel that. Then it can look again, after the letter is in. This is the plan of Chapter 4. And you see what the chemistry of this chapter is good for: *it tells you what is still missing.*

## A letter that moves its hydrogen {#sec:dhm-letter-moves}

::: figure fig:dhm-moving-h {fig=b3-02-one-letter-moves-an-h width=1}
G in its usual form and in a rare one, where one H has gone from the nitrogen to the oxygen. In the rare form G offers T the edge that A would offer, and the pair fits the frame.
:::

There is a way for a wrong pair to look right. The bases have [[tautomers>]], forms that differ in the place of one hydrogen. The usual form of G has an H on the ring nitrogen and none on the oxygen. In the rare form the H sits on the oxygen (@fig:dhm-moving-h). Then the edge of G gives and takes in other places, and it fits T in the frame of a right pair. James Watson and Francis Crick thought of this in 1953, as the paper of the next lines tells us [@kimsey2018].

It took more than sixty years to *see* it. A group around Hashim Al-Hashimi looked at a pair of G with T inside a helix in water, with magnetic resonance. Most of the time it is the shifted pair. For less than 0.4 percent of the time it jumps into the form that looks right [@kimsey2018]. There is a second way too, in which one of the bases gives its H away to the water. At neutral pH this one is a hundred times rarer. It wins when the water is more basic.

So a mistake need not be a failure of the machine. The molecule itself wears the right face for a moment. If the enzyme looks at this moment, it sees nothing wrong, for *nothing is wrong yet*. After that the H goes back, and the pair is a wrong one.

::: check chk:dhm-what-pairing-can-do
::: figure fig:dhm-check-pairing {fig=b3-02-check-what-pairing-can-do width=1}
Three wrong pairs, a, b and c, on the line of @eq:dhm-share-of-errors at 37 °C.
:::

1. Read the share of errors for each of the three pairs in @fig:dhm-check-pairing.
2. The pair b costs 6 kJ/mol more than a. What does this do to the share?
3. A cell warms from 37 to 42 °C. Do the shares go up or down? Think of the formula, and not of the cell.
4. A friend says: "Three hydrogen bonds instead of two, that is why the copy is so good." What do you answer?
:::
