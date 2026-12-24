---
title: Glass
---

Look through a window at a tree. Between you and the tree stand a few millimetres of silicon, oxygen, sodium and calcium. It is nearly the same mixture as in many a grey stone, and through the stone you see nothing. The window has never been a crystal. What is it?

## Order nearby, none far away {#sec:sil-no-order}

Take quartz, melt it, and cool the melt before the tetrahedra find their places. Each silicon atom still has its four oxygens, and each oxygen its two silicons. All corners are shared, as in quartz. The rule of @law:sil-corners still says $\ce{SiO2}$. But the rings have five members here, seven there, six at the next place, and nothing repeats.

::: figure fig:sil-glass-quartz {fig=i1-08-glass-against-quartz width=1}
A crystal and a glass, drawn flat, with three corners in place of four. Go from any large atom to its neighbours: both pictures look alike. Go ten atoms on: only in the left picture can you say what you will meet.
:::

A crystal has two kinds of order. *Order nearby* means that each atom has the right neighbours at the right distance. *Order far away* means that the pattern tells you what comes a thousand atoms later. Glass has the first and not the second.

What does the missing order cost? Almost nothing. The old table has 7.4 kJ/mol for the way from quartz to its glass [@wagman1968]. The bonds of one mole hold with 1865 (@ex:sil-two-bills), so the disorder costs less than half a percent. All the bonds are there. Only their angles are a little wrong.

Two facts about windows follow at once. A crystal can have planes where it splits, as mica does. Glass has none, so it breaks along curves. And a crystal melts at one temperature, since all its places are alike and let go together. In a glass each place is a little different. Some let go early and some late, and the glass turns soft over hundreds of degrees.

## A pinch of soda {#sec:sil-soda}

Pure silica makes a fine glass, but a dear one. Quartz melts at 1610 °C, and the melt is so stiff that it hardly runs. So glass makers cut the frame. They add sodium oxide, in the form of soda.

An oxide ion comes to a bridge between two silicon atoms, and the bridge turns into two ends:
$$ \ce{Si-O-Si + O^2- -> 2 Si-O^-}. $$ {#eq:sil-cut}
Two sodium ions stay beside the two ends and balance them. @fig:sil-soda shows the cut. One corner that was shared is now two corners that are not.

::: figure fig:sil-soda {fig=i1-08-soda-cuts-a-bridge width=1}
One bridge before and after. No silicon atom has lost an oxygen: each still has four. But the two tetrahedra are no longer tied to each other, and sodium ions sit where the tie was.
:::

::: example ex:sil-window (How many corners has a window cut?)
A soda-lime glass that eight laboratories measured has, in 100 g, 70.5 g of $\ce{SiO2}$, 8.7 g of $\ce{Na2O}$, 7.7 g of $\ce{K2O}$ and 11.6 g of $\ce{CaO}$ [@napolitano1974]. In moles that is 1.173 of $\ce{SiO2}$, and $0.140 + 0.082 + 0.207 = 0.429$ of the three metal oxides together.

Each silica brings two oxygens and each metal oxide one:
$$ \frac{N(\ce{O})}{N(\ce{Si})} = \frac{2\times\qty{1.173}{} + \qty{0.429}{}}{\qty{1.173}{}} = \qty{2.366}{}. $$
Now read @eq:sil-corners backwards. $s = 2\,(4 - 2.366) = 3.27$. A silicon atom of this glass shares 3.27 corners on average and has 0.73 of a corner cut.
:::

So window glass lies between a frame and a sheet. Out of every eleven tetrahedra three still have all four ties and eight have lost one, if no tetrahedron loses two. This is enough to change everything for the glass maker, as @fig:sil-soften shows. The glass of @ex:sil-window is soft enough to sag under its own weight at 724 °C [@napolitano1964]. That is almost 900 degrees below the melting point of quartz. The fitted curve in the figure has the same softness at 729 °C, and we use this number when we compare two curves.

::: figure fig:sil-soften {fig=i1-08-make-a-glass-less-hot width=1}
How stiff three glasses are over the temperature. The viscosity $\eta$ says how hard it is to make a liquid flow, and each step of the scale is a factor of 1000. Full lines are formulas that were fitted to measurements. Broken lines are the same formulas beyond the measured range. Data: [@napolitano1974; @srm717a].
:::

With soda and nothing else you would get a glass that water dissolves. The sodium ions leave, and the ends of the frame follow. Calcium has two charges and holds two ends at once, so lime goes in too. The recipe of windows and bottles is thus a compromise with three partners: sand for the frame, soda to cut it, and lime to keep the rain out.

Lead oxide cuts the frame as well, and it makes the glass heavy and full of sparkle. A glass with 45 percent $\ce{PbO}$ reaches the same softness more than 110 degrees lower [@napolitano1974]. Remember it when you come to @sec:sil-lead-use.

## Is a window a slow liquid? {#sec:sil-flow}

Here is a story that guides like to tell in old churches. *"See how the panes are thicker at the bottom? Glass is a liquid. In eight hundred years it has run down."* It sounds like science. It has an observation, a mechanism and a long time. So let us give it numbers.

::: model mod:sil-pane (A pane that hangs in its own weight) {lean="none: a model for an estimate"}
A pane of glass, 1 m high, stands upright and carries its own weight. Its lowest strip feels the pressure $\varrho g h$. A stiff liquid under such a load gets shorter at the rate
$$ \frac{\text{change in one second}}{\text{length}} = \frac{\varrho g h}{3\eta}, $$ {#eq:sil-pane}
where $\eta$ is the viscosity, in Pa s. The three comes from the fact that a strip that gets shorter must also get wider.

**What we leave out.** The frame of the window and the friction at the sides. Both would slow the flow. And we treat glass as a liquid at room temperature, which is what the story says.
:::

Now you need $\eta$ for a church window at room temperature. You cannot measure it in a lifetime. In 2018 a group melted a glass with the composition of a window of Westminster Abbey once more, measured how its viscosity rises on cooling, and worked out the value for a cool church. They found $10^{24}$ to $10^{25}$ Pa s [@gulbiten2018].

::: example ex:sil-pane (How long until you see it?)
Glass has about 2500 kg in a cubic metre. With $\eta = 10^{24}$ Pa s:
$$ \frac{2500 \times \qty{9.81}{} \times 1}{3\times10^{24}} = \qty{8.2e-21}{}\ \text{in one second}. $$
To get one percent shorter, the strip needs $0.01/(8.2\times10^{-21}) = 1.2\times10^{18}$ s. A year has $3.16\times10^7$ s, so this is $3.9\times10^{10}$ years. The Earth is $4.54\times10^9$ years old [@usgsage2007]. The window would need eight or nine times as long.
:::

And we chose the smaller of the two values. In 800 years the strip becomes shorter by two parts in ten thousand million. On a pane of one metre that is about the size of one atom. The group from 2018 made a more careful sum for glass that runs down a wall, and got at most one nanometre in a thousand million years [@gulbiten2018].

::: figure fig:sil-window {fig=i1-08-window-thickness width=0.95}
The time that the strip of @mod:sil-pane needs for one percent, for each viscosity. For flow within the 800 years of a church, the glass would have to be at about 480 °C. This temperature comes from the fitted curve of @fig:sil-soften, a little below the range of its measurements.
:::

::: misconception mis:sil-liquid (Glass is a slow liquid)
*"Glass is a liquid that flows slowly. Old windows prove it: they are thicker at the bottom."*

The first sentence has a true core. The *order* of a glass is that of a liquid. But whether something flows is a question about time, and the answer is ten thousand million years and more. Edgar Zanotto did this sum for a journal of physics teachers in 1998 under the title "Do cathedral glasses flow?", and his answer was no [@zanotto1998].

Then what about the thick edge? Glass from an old workshop was uneven from the first day. Whoever set the panes had to put the thick side somewhere. A test is easy to think of. Measure many panes and see how many are thick at the *top*. Flow allows none. If you meet somebody who tells the story, ask for this count. @sec:sil-flow has the sum.
:::

::: figure fig:sil-wrong-glass {fig=i1-08-misconception-glass-liquid width=1}
The story and the sum. Left, crossed out: a pane that has run down. Right: a pane that was uneven when it was made and set with the thick side below.
:::

::: figure fig:sil-check-pane {fig=i1-08-check-does-glass-flow width=0.8}
For the check: eight panes of one old window, cut through. The outlines are invented.
:::

::: check chk:glass
1. @fig:sil-check-pane has the outlines of eight panes from one window. What do they say about the story of the flow?
2. A glass has 1 mole of $\ce{Na2O}$ for 4 moles of $\ce{SiO2}$. How many corners does each tetrahedron share on average?
3. A bottle is melted and cast again. Is a new substance made? What has changed, and what has not?
4. Why does glass have no sharp melting point?
:::

So a frame can lose its order and still last longer than a planet. The next element has the opposite story. Its atoms are in perfect order, and in one winter it can fall to powder.
