---
title: Back into the melt
---

The tent is torn, the pole is bent, and you carry it to the scrap yard. Your aluminium goes into the melt again. It costs a twentieth of the first time. Now let us follow it, not for one round but for ten.

## Round after round {#sec:las-rounds}

There are two holes in the circle. Some of the metal does not come to the yard at all. It lies in a cellar, in a river, or in the bin under the kitchen sink. And of the metal that does come, a little turns into oxide in the hot melt and is taken off as a grey skin.

Call the share that is collected $c$, and the share that the melt loses $s$. Then one round leaves $c\,(1 - s)$. The next round takes the same share of what is left, and so on. After $k$ rounds the share is

$$ \bigl(c\,(1 - s)\bigr)^{k} . $$ {#eq:las-rounds}

::: example ex:las-rounds (Five rounds of a good circle)
*What you know.* 90 percent of a metal are collected, and 5 percent are lost in the melt. We chose both numbers. How much is left after five rounds, and after ten? When is half of it gone?

*Plan.* Compute the share of one round, then use @eq:las-rounds.

*Do.* One round leaves $0.90 \times 0.95 = 0.855$. After five rounds it is $0.855^5 = 0.46$, after ten $0.855^{10} = 0.21$. Half is gone after
$$ k = \frac{\ln 0.5}{\ln 0.855} = 4.4 $$
rounds, so in the fifth.

*Look back.* Nine of ten sounds like almost everything. But it is almost everything *each time*, and the misses multiply. If a round is a can that comes back after two months, half of the metal is gone in less than a year.
:::

::: figure fig:las-round-and-round {fig=m3-14-round-and-round width=1 interactive=round-and-round}
Metal in a circle with two holes: some is not collected, and some goes off in the melt. The numbers beside the arrows belong to the example. On the web page you go step by step and change both shares.
:::

You know this kind of falling from the half-life in Volume P4, and from the can in @fig:cri-can, which lost one in ten each time and nothing in the melt.

Is the circle worth it, then? Yes, and here is a better way to see it. Ask how often an atom serves before it is lost. It serves once for sure, a second time with the chance 0.855, a third time with $0.855^2$. The sum of all is

$$ 1 + 0.855 + 0.855^2 + \cdots = \frac{1}{1 - 0.855} = 6.9 . $$

One digging gives almost seven uses. With half of the metal collected it would be only $1/(1 - 0.475) = 1.9$. @fig:las-left-after-rounds shows how much the collecting decides.

::: figure fig:las-left-after-rounds {fig=m3-14-left-after-rounds width=1}
The share that is left after each round, for three shares of collecting. In all three the melt loses 5 percent. Computed with @eq:las-rounds.
:::

Which of the two holes would you close first? With $c = 0.9$, a perfect melt would bring you from 0.855 to 0.90. A perfect collection would bring you to 0.95. So the bin under the kitchen sink matters more than the furnace. For many things around us $c$ is far below 0.9, and then this is even more true.

## Guests that stay {#sec:las-guests}

So far we counted atoms and never asked who their neighbours are. But scrap is no pure metal. A car that goes through the shredder has wires of copper in its body of steel. A window frame of aluminium has screws of steel. In the melt they all come together. What then?

Oxygen can clean a melt. One blows it in, and it takes the atoms that hold it hardest. They go as oxides into the slag that swims on top. Look at the map of oxides again (@fig:cou-ellingham-turn), and ask who stands *below* the metal that you want to keep.

- **A melt of steel.** Silicon and aluminium stand below iron. They hold oxygen harder, so they are gone first. Copper and tin stand *above* iron. As long as iron is there, oxygen takes the iron. Copper stays to the end.
- **A melt of aluminium.** Aluminium stands near the bottom. Iron, copper and silicon all hold oxygen less hard. Oxygen would burn the aluminium and leave *them*. Only a few guests, such as magnesium, go before it.

So steel can be cleaned of many guests and aluminium of few. It is the same reason that makes aluminium dear in the first place (@fig:las-guests).

::: figure fig:las-guests {fig=m3-14-guests-that-stay width=1}
Two melts and their guests, a model with circles. In steel oxygen takes silicon and aluminium into the slag, and copper stays. In aluminium oxygen takes the metal itself, so iron stays. Who goes and who stays follows from the order in the map of oxides.
:::

What does a little copper do in steel? When the hot block of steel stands in the air, iron leaves its surface as oxide. Copper and tin do not. They gather under the skin [@qiang2026]. A film rich in copper melts below the heat at which steel is rolled. It runs between the grains, and the surface cracks. A share of 0.1 percent of the mass is enough for harm. Even for beams and rails the limit is usually below 0.4 percent [@raabe2023]. One rule for scrap from the shredder allows 0.20 percent in the better grade and 0.25 in the other [@quan2026].

And iron in aluminium? It hardly dissolves. When the melt becomes solid, iron and aluminium form thin hard plates of their own, and they are brittle [@krall2026]. You know from @sec:tou-make-it-sharp what a sharp and brittle thing does inside a metal.

If a guest cannot be taken out, it can be *thinned*. One adds new metal, and the share of the guest falls. That works, and it is done [@krall2026]. But it means that such a circle needs a stream of new metal for ever, even if not one atom gets lost.

The same study tries another way. It leaves the guests in the metal and breaks their plates into small round grains. Small and round, they help to make the metal strong [@krall2026]. So far this was shown with small blocks in a laboratory.

::: example ex:las-guests (Copper comes in with each round)
*What you know.* In an invented circle each round brings 0.05 percent of copper into the steel, from wires and motors that nobody took out. After how many rounds is a limit of 0.25 percent reached? What if each melt has a fifth of new steel without copper?

*Do.* Without new steel the copper grows by 0.05 each time. After five rounds it stands at 0.25 percent.

With a fifth of new steel only $0.8$ of the old mixture goes in. The first five rounds give 0.040, 0.072, 0.098, 0.118 and 0.134 percent, for each time we add 0.05 and multiply by 0.8.

*Look back.* The second row grows more and more slowly. It comes to rest at 0.20 percent, because there the new steel thins as much as the wires bring in: $(0.20 + 0.05) \times 0.8 = 0.20$. @exr:las-guests-and-new-metal asks how much new metal a given limit needs.
:::

## Sort before the melt {#sec:las-sort}

Taking a wire out of a car is work for a hand or a machine. Taking its atoms out of a melt of steel is work against entropy, and with oxygen it does not go at all. So the order is: *first sort, then melt*. And sorting needs only what you have learned in this volume, because two pieces can be parted when they differ in one property (@fig:las-sort).

::: figure fig:las-sort {fig=m3-14-sort-before-the-melt width=1}
Four questions that a sorting plant puts to each piece. A magnet pulls steel. A moving magnet makes currents in aluminium and copper, and they jump off the belt. Water lets light plastics swim. Light tells one plastic from another. Drawn, a principle and no plan of a plant.
:::

- *Does a magnet pull it?* Then it is steel, or iron, or one of few others.
- *Does it conduct?* A magnet that turns fast makes currents in a conductor. The currents make a field of their own, and the piece is thrown off the belt. Glass and plastic feel nothing.
- *Does it swim?* Polyethylene and polypropylene swim on water. PET and PVC sink.
- *Which light does it take?* Each bond takes its own infrared light. So a lamp and an eye can tell PET from PVC, piece by piece, before they are mixed for ever.

All four fail in the same place: when two materials sit in *one* piece. A cup of paper with a skin of plastic, a glued lid, a wire inside a cast part. The choice of the joint in @sec:las-screw-or-glue comes back here.

## What do you get back? {#sec:las-what-you-get-back}

Glass, paper, plastic and metal stand in the same row of bins. They have different fates, and the reason lies in their bonds. @fig:las-four-bins has the numbers of one source.

::: figure fig:las-four-bins {fig=m3-14-glass-paper-plastic-metal width=1}
What one gets back from four bins. The energies and the share that is kept in one round come from one source, for the United States [@epawarmpackaging2023]. The energy is that of one kilogram from scrap, divided by that of a new one. The two question marks have two reasons. For glass we found no value. For aluminium the source puts the loss into the energy and gives no share of its own.
:::

- **Metal.** The bond does not care who its neighbours were. Melted metal is metal, as long as no guests come with it. From scrap, a block of aluminium needs 4 percent of the energy, and cans of steel 44.
- **Glass.** It melts to the same glass. But the melting *is* the largest part of the bill, so scrap saves only a third of the energy.
- **Paper.** The fibres of wood are used again, not their molecules. Each round breaks some of them, and the short ones are washed away. Of old office paper only 60 percent come back as paper.
- **Plastic.** Each hot screw cuts some chains (@sec:lif-screw), and air and light have cut others before (@sec:tir-chain). A net of bonds, as in a rubber tyre or in the resin around carbon fibres, does not melt at all (@sec:lif-nets).

The last word hurts a champion. The rod of carbon fibre was the lightest pole and had a small bill. What happens at its end? One can grind it, and gets short bits that still carry some resin and are much weaker than the fibre was. There are chemical ways that free the long fibre and keep most of its strength, but to do it in large plants is still hard and dear [@eslamifarsani2026]. The dust of such fibres itches on the skin and does harm to the lungs, so nobody cuts or grinds them at home. When you choose a material for the bridge between two seats of a plane, its end stands in the bill too.

::: check chk:las-back
1. @fig:las-check-guest shows two melts, each with one guest. In which one can oxygen take the guest away?
2. A paper mill keeps 0.90 of the fibres in each round. How many rounds does a fibre serve on average?
3. A cup is half steel and half plastic, pressed together. A second one is of steel only and weighs more. Which one is better at the end, and which of your four questions decides it?
:::

::: figure fig:las-check-guest {fig=m3-14-check-which-guest width=1}
Two melts, drawn as a model. Left copper with a little zinc, right zinc with a little copper. Zinc holds oxygen harder than copper does.
:::
