---
title: Water does it
---

Water is the oldest enemy of a text. We think of wet books, but we mean something smaller here. A molecule of water can take a letter off its sugar, and it can turn one letter into another one. Both are hydrolysis, as you know it from an ester. And both are slow, or there would be no DNA in the world.

## A letter falls off {#sec:dmg-a-letter-falls}

In B1 you saw what a unit of DNA is made of: a phosphate, a sugar and a base (@sec:dna-three-parts). The base hangs at the sugar by one single bond from carbon to nitrogen. In A and G it is the bond from C1′ of the sugar to N9 of the base. Look at what happens there.

::: figure fig:dmg-off-falls {fig=b3-05-off-falls-a-purine width=1}
A purine leaves. A proton sits down on N7, and the bond to the sugar opens. The sugar has a plus for a moment, which its ring oxygen shares, and water adds to it. The dotted bond is the one that breaks.
:::

First a proton sits down on the nitrogen N7 of the base. Now the base pulls harder at the pair of electrons that ties it to the sugar, and at last it leaves with the pair. What stays is a sugar with a plus at C1′. The oxygen of the ring helps, for it shares one of its own pairs. Then water adds, and the sugar has an OH group where the letter was. The strand itself is still whole. It only has a place where nothing is written.

Two things follow from this picture. *Acid makes it faster*, since the first step needs a proton. *Purines go more often than C and T*. Their two rings hold the electrons better when they leave.

And the empty sugar is not at rest. Its ring can open to a chain with a CHO group at C1′. Beside such a group a proton leaves easily, and then the phosphate at C3′ can leave too. So a lost letter often ends as a cut in the strand, later.

::: definition def:dmg-dna-damage (DNA damage) {lean="none: a definition of a word, with nothing to prove"}
**DNA damage** is a chemical change after which a place in DNA is no longer one of the four letters A, C, G and T on an unbroken strand. A mark that the cell puts on a letter itself is not damage.
:::

There is one case between the two. Two sound letters can stand opposite each other and not fit, as T and G. Neither of them is damaged, but the pair is wrong, and the cell repairs it too.

::: figure fig:dmg-five-kinds {fig=b3-05-five-kinds-of-damage width=1}
Five kinds of damage, each beside the bond or the atom that changed. The sugar is drawn as a small pentagon.
:::

@fig:dmg-five-kinds shows the five kinds of this chapter. In the first the bond from sugar to base is gone. In the second C has lost its $\ce{NH2}$ group. In the third G has one more oxygen. In the fourth two neighbours are tied together. In the fifth the strand itself is cut. Note what they have in common: a chemist sees each of them without reading the text. That will matter in @sec:dmg-cut-fill-close.

## Rare for one, common for all {#sec:dmg-rare-and-common}

How often does a letter fall? Here you must keep two questions apart. How long does *one* letter wait? How many fall in *one cell*?

::: example ex:dmg-one-letter-one-cell (One letter, one cell)
A human cell has about 6.2 thousand million pairs, and each pair has one purine. Some 5000 of them fall off in a day. So for one purine the chance in a day is
$$ k = \frac{5000}{\qty{6.2}{} \times 10^{9}} = \qty{8.1}{} \times 10^{-7}\ \text{per day}. $$
The fall is a reaction of order one, and its half-life is
$$ t_{1/2} = \frac{\ln 2}{k} = \frac{\qty{0.693}{}}{\qty{8.1}{} \times 10^{-7}} = \qty{8.6}{} \times 10^{5}\ \text{days} = 2350\ \text{years} . $$

*In a life.* A letter that you watch for 80 years stays with a chance of 98 percent. And still your cell loses 5000 before tomorrow.
:::

::: example ex:dmg-three-minutes (The three minutes)
How many is that while you read a page? In an hour 5000/24 = 208 purines fall, and in three minutes a twentieth of it, which is 10. One falls every 17 seconds.
:::

In a formula we take $n$ places and a rate constant $k$ for one of them. As long as $kt$ is small, the number of lost ones is
$$ N = n\,k\,t . $$ {#eq:dmg-letters-lost}
There is nothing else in it. A small $k$ and a large $n$ make a middling $N$, and nearly everything in this chapter turns on that.

::: figure fig:dmg-rate-and-count {fig=b3-05-rate-and-count width=1}
How long you wait until one purine falls, in one letter, in a gene of 1431 pairs, and in a whole cell. One step of the scale is a factor of ten. Computed from 5000 in a day.
:::

@fig:dmg-rate-and-count shows the waiting times. For one letter you wait 3400 years on the average, for the gene of insulin about 2.4 years, and for the cell 17 seconds. The bond is the same in all three rows. *A number for one molecule tells you nothing about a cell until you count.*

## C becomes U {#sec:dmg-c-becomes-u}

The second work of water leaves the letter on its sugar and changes what it says. C has an $\ce{NH2}$ group at C4. Water adds at this carbon. For a moment C4 has four single bonds. Two protons change their places, and then ammonia leaves.

::: figure fig:dmg-c-becomes-u {fig=b3-05-c-becomes-u width=1}
From C to U in three pictures. Water adds to the C=N side of the ring at C4, two protons move, and ammonia goes. The atoms that change are in colour.
:::

$$ \ce{C4H5N3O + H2O -> C4H4N2O2 + NH3} $$

Compare it with an ester or an amide. An atom with two pairs of its own comes, a group leaves, and the C=O group is there again. The product is U. In RNA it would be a letter like all others. In DNA it is a stranger that pairs with A, where C paired with G.

How fast is this? A group in North Carolina heated solutions of the base C in closed tubes to between 90 and 200 °C, where one does not wait for centuries. From the line of their points they computed $\qty{1.6e-10}{s^{-1}}$ at 25 °C, for the base in water at pH 7 [@lewis2016]. In a single strand of DNA it was about half as fast. In a double strand it was more than a hundred times slower. Why would the helix protect a letter? The place where water must add lies inside, between two neighbours and beside its partner.

Now count, as before. With the line of the paper, one C in a double strand waits longer than $3.3 \times 10^{11}$ seconds at 37 °C. A cell has about 2.5 thousand million C. So up to about 660 of them become U in a day. If the DNA lay open as a single strand, it would be a hundred times as many. So the helix does more than carry a message. It keeps the water out.

## What cold does {#sec:dmg-in-the-cold}

The paper gives one more number, and with it you can answer the question at the start. The enthalpy of activation is 23.4 kcal/mol, which is 98 kJ/mol. The equation of Eyring (@law:pas-eyring) says how the rate depends on it.

::: example ex:dmg-in-the-cold (Fridge and ice)
Write the equation of Eyring for two temperatures and divide. The unknown factor of the entropy goes out:
$$ \frac{k_1}{k_2} = \frac{T_1}{T_2}\,\exp\left[-\frac{\Delta H^\ddagger}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)\right] . $$

*The fridge.* Take $T_1 = \qty{277.15}{K}$, $T_2 = \qty{310.15}{K}$ and $\Delta H^\ddagger = \qty{97900}{J/mol}$. The bracket is $\qty{3.84e-4}{K^{-1}}$ times $\qty{11776}{K}$, which is 4.52. So $k_1/k_2 = 0.894 \times \mathrm{e}^{-4.52} = 0.0097$. At 4 °C the change is 103 times slower.

*The ice.* With $T_1 = \qty{253.15}{K}$ the same way gives 6300 times slower.
:::

Did you guess 2 or 10? Many reactions in a kitchen slow down two or three times for 10 degrees. This one has a higher pass, and it slows down about four times for each 10 degrees near room temperature. Three such steps make a factor of about 65, and the fridge is a little colder still.

The number for ice needs a warning. The law knows warm and cold, but it does not know that water freezes. In ice the molecules cannot move about freely, and between the crystals a little salty water may stay. So read 6300 as "thousands of times", and not as a measurement.

::: figure fig:dmg-slide-temperature {fig=b3-05-slide-the-temperature width=1 interactive=cold-slows-water}
How many times slower C becomes U than at 37 °C. The line is computed with $\Delta H^\ddagger = \qty{98}{kJ/mol}$. Under 0 °C it is dashed, for nobody asked the law about ice.
:::

This is why a laboratory keeps DNA in the cold, and why old DNA is found in cold ground. In bones of the moa, a large bird of New Zealand that died out, pieces of 242 pairs had a half-life of 521 years [@allentoft2012]. The oldest DNA that was read by 2022 came from frozen earth in the north of Greenland. It is about two million years old, and its pieces are short [@kjaer2022]. In the problems you will find out why both must be so.

## Why T and not U {#sec:dmg-why-t}

Volume B1 asked why the archive has T where the message has U (@sec:dna-t-instead-of-u). Now you have the number that belongs to the answer. Up to some hundreds of times a day a C turns into U in each cell.

::: figure fig:dmg-why-t {fig=b3-05-why-t-and-not-u width=1}
On the left DNA as it is. A U is a stranger, and it can be found. On the right an invented DNA that writes U for T. The new U looks like all the others.
:::

Look at the right side of @fig:dmg-why-t. If DNA wrote U for T, an enzyme that looks for U would find it at about three places in ten. It could not tell a right U from a broken C. With the methyl group of T each right letter bears a stamp, and *each U in DNA is a mistake*. One enzyme can take them all out without reading a word of the text.

There is one weak place in this plan. Cells put a methyl group on some of their C, mostly where a G follows. It is a mark for reading, and you met it in @sec:pkg-methyl. What does water make of such a letter?

::: check chk:dmg-methyl-c
::: figure fig:dmg-check-methyl-c {fig=b3-05-check-methyl-c width=1}
The letter C, and the same letter with a methyl group at C5.
:::

1. Water adds at C4 of the right letter in @fig:dmg-check-methyl-c, and ammonia leaves. Draw the product. What is its name?
2. The first product, U, can be found as a stranger. Can the second one?
3. After the change this letter still stands opposite G. What is wrong at this place: a letter, or a pair?
:::
