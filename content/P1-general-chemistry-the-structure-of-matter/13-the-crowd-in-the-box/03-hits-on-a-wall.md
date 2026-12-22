---
title: Hits on a wall
---

A gas has a law. How little do you need to get it? Take a box and forty balls, and throw the balls in. Do not tell them about pressure, about temperature, or about Boyle.

You can do this on paper. Give each ball the mass of a nitrogen molecule, and speeds like those of such molecules at 300 K. The next section says where these speeds come from. Each ball flies straight on until it meets a wall. There it bounces off, and it loses no energy. That is the whole rule. The right end of the box is a piston, and beside it you sit and keep a list. For each hit you write down the time, and how much push the piston gets.

@fig:gas-press-the-box shows two such lists. Look at the first one. The hits come without any order, some hard and some soft. On average there are 200 of them in a nanosecond, which is a billionth of a second. Then push the piston in to half the length. The marks get twice as dense, and they do not get taller.

::: figure fig:gas-press-the-box {fig=p1-13-press-the-box width=1 interactive=press-the-box}
Forty balls at 300 K, before and after a push on the piston. Each mark is one hit in 100 ps, and its height is the push of that hit. The start is simulated: the places and the speeds of the balls are drawn by chance. From there on each way is computed. The box is 20 nm high and 3.45 nm deep.
:::

There is Boyle's law, and nobody put it in. Now you can also say what it means. In half the room a ball has half the way to the piston, so it comes back twice as often. It is as fast as before, so each hit is as strong as before. Twice the hits, the same push for each: twice the pressure.

And the vote from the start of the chapter? The balls do not swell, and they do not lean on each other. They fly about and hit the wall, and that is enough. Your bicycle stands on hits.

## One ball, two walls

Marks on a line are good for the eye. For a formula, follow one ball, as in @fig:gas-one-molecule-two-walls.

::: figure fig:gas-one-molecule-two-walls {fig=p1-13-one-molecule-two-walls width=1}
Left: a ball goes to and fro in a box, and up and down on the way. Each hit on the right wall gives a push. Right: at the hit the speed toward the wall turns round, and the speed along the wall stays.
:::

:::: derivation der:gas-hits (From one ball to a gas) {lean="none: the physics is in the assumptions, and the rest is a product and a sum"}
The box has the volume $V$ and the length $l$, so each end wall has the area $V/l$. A ball of the mass $m$ flies in it. Split its velocity into $v_x$ toward the right wall, and $v_y$ and $v_z$ along that wall.

1. *One hit.* At the wall $v_x$ becomes $-v_x$. Momentum is mass times velocity. The ball had the momentum $mv_x$ toward the wall, and now it has $-mv_x$. The wall takes up the difference, $2mv_x$.
2. *How often?* The ball must go to the left wall and back, a way of $2l$. That takes the time $2l/v_x$. What the ball does up and down on this trip changes nothing.
3. *The force.* A force is the momentum handed over in each second. In the mean it is
$$ \frac{2mv_x}{2l/v_x} = \frac{mv_x^2}{l}. $$
4. *All balls.* For $N$ balls you add $N$ such terms. Write $\overline{v_x^2}$ for the mean of $v_x^2$ over all balls. The force is $Nm\,\overline{v_x^2}/l$. The pressure is the force on each unit of area. Divide by the area $V/l$, and the length drops out:
$$ pV = Nm\,\overline{v_x^2}. $$
5. *Three directions.* For each ball $v^2 = v_x^2 + v_y^2 + v_z^2$. The crowd has no reason to prefer one direction, so the three means are equal, and each is a third of $\overline{v^2}$:
$$ pV = \tfrac13\,N m\,\overline{v^2}. $$ {#eq:gas-hits}
::::

Look at step 3 once more. Why is the speed squared? A ball that is twice as fast hits twice as *hard*, and it is back twice as *soon*. The speed counts two times.

A careful reader has two objections. The first: the balls also meet each other on the way, and then none of them makes its round trip. That is true. But when two equal balls meet head on, they swap their velocities. The second ball carries on where the first one stopped, and the wall does not notice the change (@fig:gas-balls-swap). At other angles they still share the same motion between them. So the meetings change who hits the wall, and not how hard the crowd presses, as long as the balls are small beside the gaps between them. When they are not small, the rule goes wrong, and @sec:real-gases returns to it.

::: figure fig:gas-balls-swap {fig=p1-13-balls-swap width=1}
Two equal balls, one fast and one slow, drawn at equal steps of time. (a) They meet, and each takes over the velocity of the other. (b) They fly through each other. Look only at the wall: in both pictures a ball comes at the same moment and with the same speed.
:::

The second: a real wall is not smooth. It is made of atoms that shake, and a molecule may leave it faster or slower than it came. If the wall is as warm as the gas, these gains and losses cancel in the mean.

::: example ex:gas-how-fast (A speed from a balance)
One litre of nitrogen at 25 °C and $p = \const[4]{p_std}$ has the mass \qty{1.130}{g} [@webbook2026, nitrogen, isobar at 1 bar]. How fast are its molecules? In @eq:gas-hits $Nm$ is the mass of all the gas, and divided by $V$ it is the density, $\rho = \qty{1.130}{g/L}$. So $\overline{v^2} = 3p/\rho$. Take the root, and you have the speed that belongs to the mean of the squares:
$$ \sqrt{\frac{3p}{\rho}} = \qty{515}{m/s}. $$
That is five football fields in a second. You need a balance and a pressure gauge for it, and no stopwatch.
:::

## Why do you not hear it?

Your hand feels the air as a steady press, if it feels it at all. The list beside the piston rattles. @fig:gas-hits-make-a-line shows how one becomes the other.

::: figure fig:gas-hits-make-a-line {fig=p1-13-hits-make-a-line width=1}
The pressure on the same piston, read again and again. Each point is the mean over the time that stands below. Read for 10 ps, the gauge jumps. Read for a thousand times longer, it draws a line. The hits are simulated, with the forty balls of the first box.
:::

Ten picoseconds bring two hits or so, and sometimes none. Ten nanoseconds bring two thousand, and the hard and the soft ones even out. Now make the piston as large as a real one. The wall in the figure has 69 nm². On one square centimetre of your skin the air makes about $3\times10^{23}$ hits in each second, half a mole of them. No gauge and no nerve can count so fast. What is left is a push that looks perfectly still.

## Hotter, and fewer hits

Warm the gas and let the piston move out, so that the pressure stays as it was. Do the molecules now hit the piston more often? Most people say yes. Hot means wild, and wild means more hits. Decide for yourself before you look at @fig:gas-same-push-fewer-hits.

::: figure fig:gas-same-push-fewer-hits {fig=p1-13-same-push-fewer-hits width=1 interactive=same-push-fewer-hits}
The same forty balls at 300 K and at 600 K, with one pressure. The hot box is twice as long. Each mark is a hit on the piston in 100 ps, and its height is the push.
:::

The hot gas makes *fewer* hits. It must, and you can see why from the push. The hot balls are faster, so each hit is harder. If they also came more often, the pressure would rise, and the piston would not stay. It moves out until the hits are rare enough.

How much faster are they? With @eq:gas-ideal-count the left side of @eq:gas-hits doubles from 300 K to 600 K. So $\overline{v^2}$ doubles, and the speed grows by $\sqrt2$, about 1.41. The table sets four changes side by side.

| Change | hits in each second | push of one hit | pressure |
| --- | --- | --- | --- |
| Half the volume, same $T$ | × 2 | × 1 | × 2 |
| Twice the molecules, same $V$ and $T$ | × 2 | × 1 | × 2 |
| Twice the temperature, same $V$ | × 1.41 | × 1.41 | × 2 |
| Twice the temperature, same $p$ | × 0.71 | × 1.41 | × 1 |

There is one more wrong picture to clear away. The gas swells when it is hot, but its molecules do not. In @fig:gas-swelling-is-wrong both boxes hold the same ten molecules of the same size. What grew is the speed.

::: figure fig:gas-swelling-is-wrong {fig=p1-13-swelling-is-wrong width=1}
Air of one box at 150 K and at 600 K, with an arrow for the velocity of each molecule. The arrows get twice as long, and the molecules keep their size. If you ever see a drawing with fatter molecules in the hot box, it is wrong.
:::

One riddle is still open, and it got worse. The push of a hit is $2mv_x$. A molecule of carbon dioxide has eleven times the mass of a helium atom, so it should press harder. But the two gases press alike. Something must make up for the mass, and you have all the pieces to find it.

::: check chk:hits-on-a-wall
1. You double the length of the box and keep the balls and their speeds. What happens to the number of hits on the piston, and to the push of one hit?
2. A ball flies exactly along the piston, up and down. How much does it add to the pressure on the piston?
3. A gas in a closed can is heated from 300 K to 1200 K. By which factor do the hits get harder, and by which factor more frequent?
4. Someone says: "The molecules in a tyre push the wall out all the time, like a spring." What would you answer?
:::
