---
title: Four n plus two
---

You have the levels. Now fill them, and the difference between the square and the hexagon is there at once.

## Full and half full {#sec:huc-full-and-half-full}

Every ring starts with one low level, and above it come pairs of equal levels. The first level takes two electrons, and each pair takes four. So the levels are filled up to a whole pair with 2, 6, 10, 14 electrons and so on. In one formula this is $4n + 2$, where $n$ counts the filled pairs. Benzene has six electrons. It stops exactly where a pair is full (@fig:huc-full-and-half-full).

Cyclobutadiene has four. Two go to the bottom, and two are left for a pair that has room for four. They cannot fill it, and they cannot avoid it.

::: figure fig:huc-full-and-half-full {fig=q1-12-full-and-half-full width=1}
Six electrons in the ring of six, four in the ring of four. On the left the upper pair is full. On the right it is half full, and it lies at $\alpha$, where an electron gains nothing.
:::

::: law law:huc-four-n-plus-two (Hückel's rule) {evidence=lab:huc-ring-in-a-circle lean="none: a rule for molecules; the counting under it follows from law:huc-ring"}
One flat ring in which each atom has one p function in the cloud is filled up to a whole pair if the cloud has $4n + 2$ electrons, $n = 0, 1, 2, \ldots$ Such a ring is called *aromatic*. With $4n$ electrons the last pair is half full.
:::

Read the rule slowly. It speaks of *one* ring, of a *flat* ring, and it counts *electrons in the cloud* and not atoms. Each of the three words will be needed.

## Count the gain {#sec:huc-count-the-gain}

::: example ex:huc-cyclobutadiene (Four in a square)
*What does the ring of four gain?*

*The levels.* The square stands on one corner. The heights are 2, 0, 0 and −2.

*The filling.* Two electrons at 2 and two at 0. The sum is $4\alpha + 4\beta$.

*The comparison.* Two separate double bonds have $4\alpha + 4\beta$ too. The gain is zero. All the coupling of four neighbours has brought no more than two bonds that never heard of each other.
:::

For benzene the gain was $2\beta$. And here is the answer to the question of the opening page. If you take one electron out of benzene, it comes from a level at $\alpha + \beta$, and the cloud has $5\alpha + 7\beta$. If you put one in, it must go to a level at $\alpha - \beta$, and the cloud has $7\alpha + 7\beta$. In both cases one $\beta$ is lost. Answer C is right. A thought of a missing bond and B thought of a bad place, and the two are equally bad, since the levels lie at equal distances from $\alpha$.

Is it fair to compare a ring with *separate* double bonds? This comparison misleads. A flat ring of eight has $8\alpha + 9.657\beta$, so it gains $1.657\beta$, nearly as much as benzene. But the open chain of eight atoms gains $1.518\beta$ already, and nobody calls a chain aromatic. Nearly all of that gain comes from having many neighbours, and hardly any of it from the ring. So ask a harder question: what does it bring to close the chain to a ring? For four atoms the chain has 4.472 and the ring 4. Closing the ring *costs* $0.472\beta$. For six atoms the chain has 6.988 and the ring 8. Closing it brings $1.012\beta$. For eight atoms it brings only $0.139\beta$. @fig:huc-gain-of-rings has the rings up to 14.

::: figure fig:huc-gain-of-rings {fig=q1-12-gain-of-rings width=1}
What it brings to close an open chain to a ring, with one electron for each atom. Rings with $4n + 2$ electrons gain much, and the others gain little or lose. For large rings all go to 0.727. Computed from @eq:huc-chain and @eq:huc-ring.
:::

You see a saw. Its upper teeth are the rings with 6, 10 and 14, and its lower ones are 4, 8 and 12. And you see that the teeth get shorter. In a large ring the electron hardly notices whether the number is right. Benzene is the best case, and it is also the case that everybody knows. This makes the rule look sharper than it is.

## The square gives way {#sec:huc-square-gives-way}

Is it then so bad to be a square? No gain is not a loss, and cyclobutadiene could live like two separate double bonds. That is what it does, and the picture shows why it must.

Let two opposite sides get shorter and the other two longer. A short side has a stronger coupling, $\beta(1 + d)$, and a long one a weaker coupling, $\beta(1 - d)$. The levels of this rectangle are
$$ x = 2, \quad 2d, \quad -2d, \quad -2. $$ {#eq:huc-rectangle}
The two equal levels have parted (@fig:huc-square-becomes-a-rectangle). Both electrons go into the lower one, and the sum is $4\beta(1 + d)$. This is a gain that grows in *step* with $d$. The frame does not like it, but its cost grows with the *square* of $d$. For a small $d$ the square of $d$ is always smaller. So the square falls out of its own shape at the first touch.

::: figure fig:huc-square-becomes-a-rectangle {fig=q1-12-square-becomes-a-rectangle width=1}
Left, the levels of the ring of four when two sides get shorter and two get longer. Right, what it brings for four electrons in a ring of four and six in a ring of six, in units of $\beta$. The line of the square leaves the zero at an angle. The curve of the hexagon starts flat.
:::

And benzene? Do the same with the hexagon, short and long by turns. The sum is $4 + 4\sqrt{1 + 3d^2}$, about $8 + 6d^2$. This gain grows with the square of $d$ too, like the cost. So here it is a contest of two numbers, and the frame wins: the six sides of benzene have one length (@sec:rng-one-length-six-times). For the ring of four there is no contest. Cyclobutadiene is taken to be a rectangle, with two short and two long sides [@wikipediacyclobutadiene2026].

This gives the opening question its answer. Six electrons make a full floor, and the ring gains by staying what it is. Four leave a half full one, and the molecule moves its atoms until the floor is split. Then it is an ordinary molecule with two double bonds, squeezed into corners of 90 degrees and with a border that lies close together. The next molecule that comes by finds an open door.

## Rings with a charge {#sec:huc-ions-of-rings}

The rule counts electrons and not atoms. So a ring of five should be good if it has *six* electrons, one more than it brings: an ion with a minus charge. A ring of seven should be good with one electron less, as an ion with a plus charge. And a ring of three needs two electrons, one less than it has (@fig:huc-ions-of-rings).

::: figure fig:huc-ions-of-rings {fig=q1-12-ions-of-rings width=1}
Three rings that take a charge to get the right number: three atoms with two electrons, five with six and seven with six. Below each ring its levels.
:::

All three are known. Cyclopentadiene is a compound of carbon and hydrogen only, and still it gives away a proton nearly as well as water does. Its $\mathrm{p}K_\mathrm{a}$ is 16 [@wikipediacyclopentadiene2026]. What is left behind is the ring of five with six electrons. For the ring of seven the story ran the other way. A compound with bromine was made in 1891. It dissolved in water and not in many of the liquids that dissolve such compounds. In 1954 William von Eggers Doering and Lawrence Knox found out why. It was a salt: a ring of seven with a plus charge, and a bromide ion beside it [@wikipediatropylium2026].

::: remark rem:huc-one-ring (Where the rule is silent)
The counting was made for one ring. Pyrene has four rings that share sides, and 16 electrons, and coronene has 24. Both are numbers of the form $4n$, and both molecules are aromatic [@wikipediahueckelrule2026]. For such molecules write the matrix. The matrix knows nothing of any rule and gives the right sum. The rule also does not check whether a ring *can* be flat. A flat ring of ten equal corners would have angles of 144 degrees, and the frame of carbon is built for 120.
:::

Fill rings yourself in @fig:huc-fill-the-ring, one electron after the other. In the rings with 3, 5, 6 and 7 atoms one number of electrons is the best. In the rings with 4 and 8 you find a flat stretch, where four electrons come in and none of them gains anything.

::: figure fig:huc-fill-the-ring {fig=q1-12-fill-the-ring width=1 interactive=fill-the-ring}
The sum of $x$ over all electrons, for rings with 3 to 8 atoms, against the number of electrons. The larger the sum, the lower the cloud. On a screen you choose the ring and the electrons and see the levels fill.
:::

::: check chk:huc-four-n-plus-two
1. Which of the six rings in @fig:huc-check-four-n-plus-two have a filled pair at the top or only the lowest level filled?
2. The ring of eight carbon atoms takes up two electrons. What does the rule say about the ion?
3. A friend says: "Cyclobutadiene is unstable because the levels at $\alpha$ are bad." What is missing in the sentence?
4. Set $d = 1$ in @eq:huc-rectangle. Which molecule do you have now?
:::

::: figure fig:huc-check-four-n-plus-two {fig=q1-12-check-four-n-plus-two width=1}
For @chk:huc-four-n-plus-two. Six rings with their charges. Each corner is a carbon atom with one hydrogen atom.
:::
