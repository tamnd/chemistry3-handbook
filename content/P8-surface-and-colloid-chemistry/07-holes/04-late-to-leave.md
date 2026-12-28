---
title: Late to Leave
---

Fill a bucket and pour it out, and at each height it holds the same amount on both ways. Now let vapour go into a solid with holes and take it out again. *On the way back the solid holds more.* The pressure is the same, the temperature is the same, and still there are two answers.

::: figure fig:por-loop {fig=p8-07-loop width=1}
Up and down with nitrogen at 77 K. Left, a computed solid with open round holes of 10 nm, 11 nm and 12 nm. Right, the measured points of MCM-41 [@pygaps2026], with holes of about 3.3 nm. Both have a loop, but the right one is so narrow that you have to look for it.
:::

::: definition def:por-hysteresis (Adsorption hysteresis) {lean="none: a definition"}
If a solid holds more gas on the way down than on the way up at the same pressure, and this comes out again each time, we speak of **adsorption hysteresis**. The two ways make a loop in the curve.
:::

"Each time" is part of it. A solid that has not had the time to come to rest also gives two curves. Wait longer, and those two come together. A true loop stays.

You know the word from Chapter 3, where the rim of a drop stood in two places (@def:wtn-hysteresis). There, too, the end of the story depended on the way. We give two reasons for the loop. The first one needs only one straight hole.

## First reason: two faces {#sec:por-two-faces}

In the theorem of the last section there was a hollow face at the end of the liquid. But where does this face come from on the way *up*? At the start the hole is empty. On its wall is a coat of liquid, and the face of this coat is not half of a ball. It is the inside of a *tube*. It is curved in one direction only.

::: figure fig:por-two-faces {fig=p8-07-two-faces-up-and-down width=1}
The same open hole on two ways. Above, on the way up, the coat has the face of a tube, with one curve. Below, on the way down, the full hole has a face like the inside of a ball at each end, with two curves.
:::

A face with one curve has only half of the pull. That is @thm:crv-laplace for a tube: $\gamma/r$ in place of $2\gamma/r$. So the hole must wait until the vapour is thicker.

::: theorem thm:por-loop (An open tube fills late) {lean="none: a line from two known formulas"}
Let an open round hole have the free radius $r$, the same on both ways. It empties at $x_\mathrm{down}$ and fills at $x_\mathrm{up}$, with
$$ \ln x_\mathrm{down} = -\frac{l_\mathrm{K}}{r}, \qquad \ln x_\mathrm{up} = -\frac{l_\mathrm{K}}{2r}, \qquad\text{so}\qquad x_\mathrm{down} = x_\mathrm{up}^{\,2}. $$ {#eq:por-loop}
This holds if no plug forms by chance before $x_\mathrm{up}$.
:::

::: proof
*Down.* The full hole has a face like half of a ball at its end. This is @thm:por-condensation.

*Up.* The coat has the face of a tube with the radius $r$. Its extra pressure is $-\gamma/r$, half of that of the ball, and the logarithm of the vapour pressure goes with it. At this $x$ the coat is just at rest. If now one molecule more sits down, the free room gets narrower, so $r$ gets smaller, and the coat needs a *lower* vapour pressure than there is. So it takes more, gets still narrower and takes still more. Nothing stops this until the hole is closed.
:::

It is the story of the drop in Chapter 2, turned inside out. There a drop that had once passed its critical size grew without an end. Here a coat grows until it closes the hole.

Try the rule. A hole that empties at 0.81 fills at 0.90. One that empties at 0.64 fills at 0.80. The wide holes have both numbers near 1, and there the loop is narrow for this reason.

## Why the finest holes have hardly a loop {#sec:por-chance}

For MCM-41 the rule fails badly. It empties near 0.38, so it should fill near 0.6. In fact it fills near 0.39. What is wrong? Look at the last sentence of the theorem.

A plug could form by chance. Molecules of the coat move all the time, and somewhere the coat can swell until it touches itself. As soon as there is a plug, it has two hollow faces like balls, and the hole fills at once. So the question is: how much does a plug cost? For a moment it needs new skin, about as much as $r^2$. The price is about $\gamma r^2$. Compare it with $kT$, the small change that each molecule has in its pocket. From $l_\mathrm{K}$ one finds, for nitrogen at 77 K, $\gamma/(kT) = \qty{8.3}{nm^{-2}}$. Then:

| free radius $r$ | 1.0 nm | 2 nm | 3 nm | 5 nm | 10 nm |
| ------------------------ | -----: | -----: | -----: | -----: | -----: |
| price of a plug, in $kT$, about | 8 | 33 | 75 | 210 | 830 |

Table: What a plug costs. An estimate, good to a factor of three.

The factor $e^{-8}$ is small, but there are many places and much time. The factor $e^{-210}$ means never. *So a hole of 3 nm finds its plug, and a hole of 12 nm waits for the end of the coat.* This is why the loop goes away in the finest holes. This, too, is the hill of Chapter 2 (@sec:crv-the-hill).

## Second reason: a neck {#sec:por-neck-and-cave}

Most holes are not straight tubes. In a heap of balls or a dried gel there are caves with narrow necks.

::: figure fig:por-neck {fig=p8-07-neck-and-cave width=1}
A cave behind a neck. On the way up the neck fills first and the cave later. On the way down the cave would like to empty, but the neck in front of it is still full. When the neck lets go, both empty together.
:::

On the way *up* the neck fills early and the cave late, each at its own pressure. On the way *down* the cave wants to empty first, for it is wide. But its liquid has no free face. The neck is closed with liquid, and there is no way out for the vapour. The cave has to wait until the neck empties. So the way down tells the width of the *neck*, and the way up tells more about the *cave*. This is called pore blocking [@rigby2026].

It depends on the sizes. If the cave is less than twice as wide as the neck, the full neck gives the cave a hollow face to start from, and both fill together. Then the curve looks like that of one plain tube [@rigby2026].

## A step that belongs to the gas {#sec:por-false-step}

What if the neck is so narrow that it would only empty at $x = 0.2$? Does the cave wait for that? It does not. The liquid in the cave is under a strong pull, because its pressure is low. It is stretched. At some point it tears, and a bubble opens in its middle. The cave empties through the full neck, molecule by molecule, and the neck stays full.

With nitrogen at 77 K this happens at about $x = 0.4$ to 0.5, whatever the width of the cave or the neck, when the neck is narrower than about 4 nm [@rigby2026].

::: figure fig:por-false-step {fig=p8-07-false-step-at-042 width=1}
Three computed solids with caves of 8 nm, 12 nm and 20 nm behind necks of 3 nm. On the way up they differ. On the way down all three drop at the same place, for there the liquid tears. Our example.
:::

So a drop near 0.45 on the way down is a warning. Turn it into a width, and you get 3.7 nm for *each* such solid. That is not the hole. It is the strength of liquid nitrogen. A test is easy: look at the way up. A true hole of 3.7 nm shows a step on both ways, as MCM-41 does.

## Which way do you read? {#sec:por-which-way}

| The holes are | Way up tells | Way down tells |
| :-------------------- | :-------------------------- | :-------------------------- |
| open, finer than 4 nm | the width, with the ball face | the same |
| open and wider | the width, with the tube face | the width, with the ball face |
| caves behind necks | the caves, roughly | the necks |
| caves, necks below 4 nm | the caves, roughly | nothing about the solid |

Table: What the two ways of a loop know. "Ball face" means @eq:por-condensation, and "tube face" the half of it.

If you do not know what your holes are like, the way up is mostly the better one [@klobes2006]. And if the two ways give the same width, each with its own face, you have learned something about the shape too.

::: check chk:por-loop
1. An open hole empties at $x = 0.49$. Where does it fill?
2. Why does the coat on the wall have only one curve?
3. You measure a loop, wait for one hour at each point in place of one minute, and the loop gets half as wide. What do you say about the loop?
4. A solid drops at $x = 0.45$ on the way down. On the way up nothing happens before 0.8. Has it holes of 3.7 nm?
:::
