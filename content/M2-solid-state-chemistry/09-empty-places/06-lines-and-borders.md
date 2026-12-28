---
title: Lines and borders
---

Not all faults are points. Look at a grain of salt from the kitchen under a strong lens. Often it is not one cube but several that have grown into each other. Where two of them meet, the rows of one do not fit the rows of the other.

## Faults with a length and faults with an area {#sec:vac-lines}

@fig:vac-borders shows three sizes of faults. At a *point* one place is wrong, and three steps away you see nothing of it. In a *line* one half of the crystal has a layer more than the other half, and this layer ends somewhere inside. The place where it ends is a line that runs through the crystal. At a *border* two grains with different directions touch.

::: figure fig:vac-borders {fig=m2-09-grains-and-borders width=1}
Left: a point. Middle: a line, seen from its end. Right: a border between two grains.
:::

Why does this matter? Pull at the upper half of the middle crystal, to the right. The additional layer does not have to drag the whole upper half with it. It takes over the lower half of the next layer, and that one now ends. So the fault moves on by one step, and only one row of neighbours had to let go. This is how metals bend. How strong a solid is depends on such lines, and this story belongs to a volume of its own, M8. At borders other things happen: foreign ions gather there, and ions walk along them more easily than through the grain. You will meet borders again in Chapters 10 to 12.

A border of grains is no point defect, and no crowd of point defects either. You can fill each empty place at a border, and the border is still there. For the two grains still point in different directions.

## Which faults must be there {#sec:vac-must}

In Section 9.3 the crystal made its empty places by itself, because a choice among many places is worth so much. Does the same hold for lines and borders?

::: example ex:vac-line (The bill for one line)
*A line runs through a grain of 0.30 mm. Suppose that it costs only 1 eV for each 400 pm of its length, which is a number for this example. Does the grain gain by making it, at 800 K?*

*Cost.* There are $0.30 \times 10^{-3}/(400 \times 10^{-12}) = 7.5 \times 10^5$ steps, so 750,000 eV.

*Gain.* The line can enter at any of about $(7.5 \times 10^5)^2$ places, and this is worth $k_\mathrm{B}T\ln(5.6 \times 10^{11}) = 0.069 \times 27 = \qty{1.9}{eV}$. Let it also bend at each step, into one of three directions. This is worth $k_\mathrm{B}T\ln 3 = \qty{0.076}{eV}$ for each step, and 57,000 eV for all steps.

*Look back.* The cost is thirteen times larger than the gain, and a longer line only makes both larger. A crystal in balance has no such line.
:::

A point pays once, and then it may choose among all places of the crystal. A line pays for each step, and for each step it has only a few directions to choose from. A border pays for each piece of its area. This is the whole difference (@fig:vac-in-balance).

::: figure fig:vac-in-balance {fig=m2-09-what-can-be-in-balance width=1}
Point, line and border. Only the point pays for itself.
:::

So why are real solids full of lines and borders? Because they were made that way. A melt begins to freeze at many places at once, and each beginning has its own direction. The grains grow until they meet. Afterwards the crystal would gain by losing its borders. But for this many ions would have to walk, and in the cold they do not. When it is hot, large grains do grow at the cost of small ones. Lines and borders tell the *past* of a crystal. Empty places tell its *temperature* or its dirt.

::: example ex:vac-grain (One grain from the salt cellar)
*How many of its own empty sodium places does a grain with an edge of 0.30 mm have in balance, at 800 K and at 298 K?*

*Places.* A cell has the edge 564.01 pm. So the grain has $(0.30 \times 10^{-3}/564.01 \times 10^{-12})^3 = 1.5 \times 10^{17}$ cells and $6.0 \times 10^{17}$ places for sodium.

*At 800 K.* With 4.7 in a million there are $2.8 \times 10^{12}$ empty places, about three million million. If only the cost counts, there are $1.3 \times 10^{11}$.

*At 298 K.* The share is $2.6 \times 10^{-17}$, and so there are 16. If only the cost counts, there is about one.

*Look back.* A cold, pure and patient grain of salt would come close to being perfect. The grain in your kitchen has calcium in it, and so it is far from this.
:::

## Who was right? {#sec:vac-who}

Now you can judge the argument from the first page. With patience and a trick you can grow a crystal without lines and without borders. For silicon this is done in factories, with crystals 20 cm wide [@taishi2002]. In this the first person is right. But the empty places come by themselves, in any crystal that is large enough and warmer than 0 K. In this the second person is right, and nobody can do anything about it.

::: check chk:vac-must
1. A crystal has 40 empty places side by side in one layer, like a small disc. Is this still a point defect? Give a reason.
2. A piece of metal is heated for a long time. Its grains grow, and it has more empty places while it is hot. Why does one kind of fault go down, and the other one up?
3. How large would a grain of pure salt have to be, to have one million empty sodium places in balance at 298 K? Use the result of @ex:vac-grain.
:::
