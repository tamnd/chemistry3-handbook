---
title: Ball or sheet
---

Put molecules with a head and a tail into water, more than a few. The tails go together and the heads stay outside. This can be done in more than one way. Soap makes small balls. The lipid of egg yolk makes sheets. What decides? It is their shape.

## The number that decides {#sec:lip-packing}

Three lengths of a molecule are enough. The head covers an area $a$ on the surface. The tails fill a volume $v$. And a tail cannot be longer than $l$, its length when it is stretched.

Think of a ball with $N$ molecules. The tails fill it, so $\tfrac{4}{3}\pi r^3 = N v$. The heads cover it, so $4 \pi r^2 = N a$. Divide the first by the second:

$$ \frac{r}{3} = \frac{v}{a}, \qquad\text{so}\qquad r = \frac{3v}{a} . $$

The middle of the ball is not empty. Some tail must reach it, so $r$ cannot be larger than $l$. This gives $v/(a\,l) \le 1/3$. The same count for a long rod gives $r = 2v/a$ and the border $1/2$, and for a flat layer it gives a thickness $v/a$ and the border 1.

::: law law:lip-packing (The packing number) {lean="none: a count with volumes and areas; the head area is not a fixed length"}
For a molecule with tails of volume $v$, stretched length $l$ and an area $a$ for each head, form the number
$$ p = \frac{v}{a\,l} . $$ {#eq:lip-packing}
With $p$ up to 1/3 the molecules can make balls. From 1/3 to 1/2 they make rods, from 1/2 to 1 sheets, and above 1 the layer curves the other way, with the heads inside.
:::

In words: $p$ compares a molecule with a box. The box has the head as its lid and is as deep as the tail is long. A cone fills a third of the box, and cones side by side make a ball. A molecule that fills more than half of the box makes a sheet (@fig:lip-cone).

::: figure fig:lip-cone {fig=b1-11-cone-and-cylinder width=1}
Two shapes and what they fill. A cone has a wide head and one thin tail, and cones close to a ball. A shape that is nearly a cylinder has two tails under one head, and it makes a flat sheet. The two boxes show the number $p$.
:::

For the tails we need $v$ and $l$. For a chain with $n$ carbon atoms the table values are, in nanometres [@nagy2022]:

$$ v = \qty{0.0274}{} + \qty{0.0269}{}\,n, \qquad l = \qty{0.15}{} + \qty{0.1265}{}\,n . $$ {#eq:lip-tail-size}

One nanometre is 10 Å, and we use nm in this chapter.

::: example ex:lip-shape (One tail or two)
**Which one makes balls: a soap-like molecule with one tail of 12 carbon atoms, or a phospholipid with two tails of 16?** *Take 0.60 nm² for the head of the first and 0.65 nm² for the head of the second [@bionumbersarea2026]. The 0.60 is our choice, and we test it below.*

*One tail.* $v = 0.0274 + 0.0269 \times 12 = 0.350$ nm³ and $l = 0.15 + 0.1265 \times 12 = 1.67$ nm. So $p = 0.350/(0.60 \times 1.67) = 0.35$, close to the border of the ball.

*Two tails.* $v = 2 \times (0.0274 + 0.0269 \times 16) = 0.916$ nm³ and $l = 2.17$ nm. So $p = 0.916/(0.65 \times 2.17) = 0.65$. That is a sheet.

*How many are in the ball?* A ball of radius $l$ has room for $\tfrac{4}{3}\pi \times 1.67^3/0.350 = 56$ tails. Its surface has room for $4\pi \times 1.67^2/0.60 = 58$ heads. The two numbers agree, so our 0.60 was not bad.

*Check with nature.* A molecule of this kind, with 12 carbon atoms and a sulfate head, has been counted by many groups. They find 54 to 74 molecules in a ball [@hamley2024].
:::

Now a surprise. Make the tail longer, and $v$ grows, but $l$ grows too. From 8 to 18 carbon atoms the quotient $v/l$ stays between 0.209 and 0.211 nm². So the length cancels! What is left is a rule that you can keep in your head:

$$ p \approx \frac{\qty{0.21}{nm^2} \times \text{number of tails}}{a} . $$

::: figure fig:lip-slide {fig=b1-11-slide-the-tail interactive=slide-the-tail width=1}
The number $p$ for one and for two tails against the area of the head. The four fields are ball, rod, sheet and turned over. On the screen you choose the tails, their length and the head. Try to leave the field "sheet" with the length and nothing else.
:::

A second tail doubles $p$, and this is why cells use lipids with two. A small head makes $p$ larger too. The length does something else: it decides how thick the sheet is.

## Count the sheet {#sec:lip-count}

::: definition def:lip-bilayer (Bilayer) {lean="none: a definition, with nothing to prove"}
A **bilayer** is a sheet of two layers of lipid molecules in water. The tails of both layers meet in the middle, and the heads face the water on both sides.
:::

::: figure fig:lip-ball-sheet {fig=b1-11-ball-and-sheet-cut width=1}
A ball of 56 molecules with one tail and a piece of a sheet, both cut open and drawn to one scale. Nothing in the picture is hollow: the tails fill the middle.
:::

How thick is it? In a flat layer each molecule has the area $a$ and fills it with the volume $v$ of its tails, so the tails take $v/a = 0.916/0.65 = 1.41$ nm. Two layers have 2.8 nm of oil. The measured value is about 3 nm for the oily part and about 4 nm for the whole membrane [@bionumbersthickness2026]. We used a volume and an area, and a thickness came out that fits.

Look at this once more. The stretched tail would have 2.17 nm, and in the sheet it has 1.41. That is a part of 0.65, and it is $p$ again. So the tails of a sheet are not stretched. They are crumpled, and @sec:lip-flow makes use of it.

::: example ex:lip-count (How many lipids has a bacterium?)
**How many?** *Take the model bacterium of Chapter 1, 1 µm wide and 2 µm long with round ends. Each head covers 0.65 nm².*

*The area.* The middle part is a tube with $\pi \times 1 \times 1 = 3.14$ µm². The two ends make one ball with $\pi \times 1^2 = 3.14$ µm². Together this is 6.28 µm², and both layers have 12.6 µm².

*The count.* One µm² is $10^6$ nm². So $12.6 \times 10^6/0.65 = 1.9 \times 10^7$. That is 19 million molecules.

*A second way.* The dry mass of the model is 0.30 pg, and a tenth of it is lipid, 0.030 pg. With about 760 g/mol this is $0.030 \times 10^{-12}/760 \times 6.022 \times 10^{23} = 2.4 \times 10^7$, 24 million. The two numbers are as near as such estimates get.

*What did we leave out?* Proteins take up about half of the area of a real membrane [@bionumberslipids2026]. Then half of our lipids have no place in this sheet. And some bacteria have a second sheet around the first one. The one error makes the number smaller and the other one makes it larger.
:::

::: example ex:lip-red-cell (The table of Gorter and Grendel)
**How large is the skin of the red cells in one millilitre of blood?** *There are about 5 million cells in each microlitre, and each of them has about 136 µm² of surface [@wikipediaredcell2026].*

One millilitre has $5 \times 10^9$ cells. Their skins have $5 \times 10^9 \times 136 \times 10^{-12} = 0.68$ m². A film with a single layer from all their lipids would have twice this area, 1.36 m². That is the top of a desk, from one millilitre.

*The point of the experiment.* Nobody has to know the size of a molecule. One area divided by another area gives a number without a unit, and the number is the count of the layers.
:::

## Why it has no edge {#sec:lip-edge}

What holds the sheet together? Now you can compute it. Pull one phospholipid out of the sheet into water. Its tails lie together as a thick thread with a cross-section of 0.42 nm² and a length of 2.17 nm. The side of this thread is about 5 nm². Each nm² of oily surface costs about 10 kJ/mol in water (Chapter 2). So the price is about 50 kJ/mol, and that is 20 times $RT$. The share of molecules that are out in the water is of the order of $\mathrm{e}^{-20}$, about two in a thousand million. No bond holds the molecule. *The water does not let it out.*

The same price has to be paid at an edge, for there the tails of the last row meet water. How can a sheet get rid of its edge? It can close to a ball (@fig:lip-edge).

::: figure fig:lip-edge {fig=b1-11-why-the-edge-closes width=1}
A flat piece with an edge, a cup and a closed ball. The edge is red where tails touch water. It gets shorter while the sheet bends, and in the ball it is gone. The ball has water inside. It is a sheet all around, and not the small ball of one layer.
:::

::: remark rem:lip-size (Why a large sheet must close)
A disc with radius $R$ has an edge of $2 \pi R$, so the price of the edge grows with its size. The bending costs something too. Each small patch of a ball costs in proportion to $1/r^2$, and there are $4\pi r^2$ of area. The two cancel, and a large ball costs as much bending as a small one. So a small disc can stay flat, and from some size on closing pays. A ball has the area of the disc when $4 \pi r^2 = \pi R^2$, so $r = R/2$.
:::

This is what a wall of bricks cannot do. Make a hole in the sheet, and the hole has an edge. The sheet closes it, for the same reason and without anybody's help. Pull the sheet at two sides until its neck is thin, and the neck can close to two balls. A cell that parts into two needs proteins that pull the neck together. It needs nobody who sews it up. Only stretching goes badly. When the area grows by more than a few percent, water reaches the tails, and the sheet tears [@wikipediabilayer2026].

::: check chk:lip-ball-or-sheet
@fig:lip-ball-or-sheet has four molecules, A to D, with the area of the head beside each.

1. Compute $p$ with the short rule. Which of them make balls, and which make sheets?
2. Which of them has a small head for its tails? What does it do if it is by itself?
3. Molecule A is mixed into a sheet of molecule C, a little and then more and more. What happens to the sheet in the end?
:::

::: figure fig:lip-ball-or-sheet {fig=b1-11-check-ball-or-sheet width=1}
For @chk:lip-ball-or-sheet. Four molecules as signs: the number of tails and the area of the head.
:::
