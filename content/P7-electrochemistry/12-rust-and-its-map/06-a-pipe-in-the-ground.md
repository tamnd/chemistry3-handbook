---
title: A pipe in the ground
---

Under a street lies a gas pipe of steel. It has a coat of plastic or tar, and the coat has some holes, because every coat has. You cannot see the holes, and you cannot get to them. How do you keep the iron in the holes from leaving?

## Zinc at the end of a wire {#sec:pou-zinc-at-a-wire}

You know the answer in words from Volume P2: join the iron to a metal that gives more easily. For a pipe that metal need not be a coat. It can lie in the soil some metres away, with a wire between.

::: figure fig:pou-pipe-with-zinc {fig=p7-12-pipe-with-zinc width=1}
A pipe with a hole in its coat, a block of zinc and a wire. Electrons run through the wire to the pipe. In the soil the ions close the circle. At the hole oxygen gets its electrons from the zinc. A sketch.
:::

Now say it with the two lines. Oxygen comes to the hole at its ceiling and takes 21.6 µA/cm². Before, all of this came from the iron. Now the zinc sends electrons in, the potential of the pipe falls, and the iron line falls with it. The oxygen does not notice. It gets its full share all the time. What changes is who pays.

::: figure fig:pou-pull-it-down {fig=p7-12-pull-it-down width=1 interactive=pull-it-down}
A current from outside pulls the crossing down. The full bar is the part of the oxygen that iron still pays, and the open bar is the part that comes through the wire. On paper you see four stages. On the site you slide the current. The lines are invented, as in @fig:pou-two-lines-cross.
:::

::: example ex:pou-how-far-down (How far is far enough?)
Engineers in the United States hold a steel pipe at −0.85 V or lower against a half cell of copper and copper sulfate [@cfr192d]. By how much does this slow our invented iron?

*The zero.* The same rule gives this value against a saturated calomel electrode: −0.78 V [@cfr192d]. With 0.244 V for that electrode we get $-0.78 + 0.244 = \qty{-0.536}{V}$ against SHE.

*The way down.* The free crossing was at −0.453 V. So the pipe goes down by 0.083 V.

*The loss.* The iron line has a factor of ten for 0.118 V, so the loss falls by $10^{0.083/0.118} = 5.1$. From 251 µm in a year, 50 are left.

*The current.* Iron still pays 4.2 of the 21.6 µA/cm². The wire must bring the other 17.4.
:::

One tenth of a volt is a factor of seven. This is why a small shift on a meter is worth so much. The same rule book accepts a shift of 0.100 V as enough for steel [@cfr192d].

## Both axes at once {#sec:pou-both-axes}

Look at −0.536 V on the map of iron. It is still 0.05 V *above* the field "safe". Did the engineers stop too early?

There is a second effect, and it goes along the other axis. Where oxygen takes electrons, hydroxide is made:
$$ \ce{O2(aq) + 2H2O(l) + 4e- -> 4OH-(aq)}. $$
Before, the iron ions took it away as rust. Now no iron ions come, and the hydroxide stays. In wet sand or soil it can only leak away slowly. So the liquid at the steel becomes basic and poor in oxygen, and a film of oxide can grow under it [@martinelliorlando2024].

So a block of zinc moves the pipe *down*, and in time it moves it to the *right*. The oxygen gets less, too. All three help. So a pipe may need less current later than on the first day.

::: figure fig:pou-both-axes {fig=p7-12-both-axes width=0.9}
What zinc does to a pipe, on the map of iron. The first step is down, in minutes. The second is to the right and slower, when hydroxide gathers at the steel. The size of the second step is a guess, and the figure shows it as a dashed arrow.
:::

You met the other side of this in Volume P2. On the copper of the ships the basic water let a crust fall, and weeds could sit on it.

## Too much of a good thing {#sec:pou-too-much}

Why not pull the pipe down by a whole volt, to be safe? Look at the map again. Below its lower line water gives hydrogen. Then you pay for electrons that make gas and protect nothing. The gas can lift a coat from the pipe, and hydrogen atoms can creep into a strong steel and make it brittle (Volume M8).

And there is a metal for which too low is dangerous in itself. The rule book warns about aluminium: below −1.20 V on the same scale it may corrode, "from the build-up of alkali on the metal surface" [@cfr192d]. This sounds upside down, but the map has room for it. Aluminium has a skin only between two values of pH, and too much alkali carries it out of the skin field on the right. In @exr:pou-aluminium you compute the two values.

## Who pays, and how much? {#sec:pou-who-pays}

The electrons are not free. Zinc pays with itself.

::: example ex:pou-zinc-bill (The bill for bare steel)
A bare steel wall stands in still salt water. How much zinc does one square metre need in a year, if zinc pays for all of the oxygen?

*The current.* The ceiling is 0.216 A/m².

*The charge of a year.* $0.216 \times 3.156\times10^{7} = \qty{6.82e6}{C}$ for each square metre.

*The zinc.* Two electrons for each atom, so $6.82\times10^{6}/(2 \times 96{,}485) = 35.3$ mol, or 2.3 kg.

*With paint.* If paint covers all but one part in a hundred, the bill is 23 g.
:::

So a coat and a current belong together. The coat makes the bill small, and the current looks after the holes. This is a better answer than either of them could give. The zinc does not have to be near to each hole, but the soil must conduct: in dry sand the reach is short.

If you do not want to pay with zinc, a source of current from outside can do the pushing, with a lump of some other conductor in the soil as its second pole. Then a mistake with the poles is costly. If the pipe is joined to the wrong side, it dissolves, and by @eq:cor-faraday each ampere takes 9.1 kg of iron in a year. Another pipe in the same soil can be hurt, too, when the current takes a short cut through it. @exr:pou-neighbour follows that current.

::: check chk:a-pipe-in-the-ground
1. Zinc is joined to a pipe. Does the current of the *oxygen* at the pipe get smaller, larger, or stay the same? Say why.
2. A meter shows −1.10 V for a steel pipe against a half cell of copper and copper sulfate, whose own potential is +0.31 V. Where is that against SHE, and on which side of the hydrogen line, if the pH at the steel is 10?
3. The zinc of a ship is still like new after a year. Is this good news?
4. A coat of paint and a coat of zinc both have a scratch. Compare what happens in the two scratches. Use the word "potential".
:::

You have now two lines, a map, a scale and a way to move a point. It is time to use them on something that rusts. The next section is for a kitchen table, and the one after it goes back to the Mississippi.
