---
title: Grains that never rest
---

Stir a cup of tea and leave it. The swirl slows down, and after a minute or two the surface is still. Everything that moves in water comes to rest. Is there anything that does not?

In June 1827 the botanist Robert Brown looked through a strong lens at the pollen of a flower, *Clarkia pulchella*, in a drop of water. Grains of pollen can break open in water and let out much smaller particles. Brown saw many of these "evidently in motion" [@pearle2010]. He watched until the water had dried up. The smallest ones never stopped.

Were they alive? At first Brown thought that he had found the building pieces of living things. Then he did what a good doubter does, and tried dead matter. He crushed glass and stones, and even "a fragment of the Sphinx". Every powder that was fine enough danced in the water [@pearle2010]. So life has nothing to do with it.

## Follow one grain

About eighty years later Jean Perrin and his helpers followed single grains of a resin called mastic. Each grain was about one micrometre across, one thousandth of a millimetre. Every 30 seconds they marked on squared paper where the grain was, and then they joined the marks with straight lines. @fig:ato-brownian-track shows three of these drawings.

::: figure fig:ato-brownian-track {fig=p1-01-brownian-track width=0.85}
Three grains in water, from page 165 of Perrin's book [@perrin1913]. A dot marks the grain every 30 s. Sixteen squares of the grid are 50 µm. The page is in the public domain.
:::

Many people read @fig:ato-brownian-track in a wrong way. The lines are not the path of the grain. Perrin warns that they give only a feeble idea of it: had he looked a hundred times more often, each short line would have become a drawing as tangled as the whole [@perrin1913]. We know the dots, and nothing between them. @fig:ato-track-look-closer shows with a simulated grain what he meant.

::: figure fig:ato-track-look-closer {fig=p1-01-track-look-closer width=1 interactive=look-closer}
One simulated walk, marked seldom and marked a hundred times as often. The nine dots are the same. The line on the left is 45 µm long and the one on the right 426 µm, so the track does not even have a length of its own. On the web page you can look more often, step by step.
:::

What moves the grain? One could think of currents, like those that carry the dust in a sunbeam. But dust in a sunbeam drifts together, and all specks near each other go the same way. Two grains in still water pass close by, and neither cares about the other. The motion is the same on a quiet night in the country and beside a busy street, and it is the same after the water had a long time to settle. The physicist Louis-Georges Gouy tested all this, and Perrin used it in his argument [@perrin1910].

One cause is left, and it lies inside the water. If water is made of molecules that never stop moving, they hit the grain from all sides, without end.

## Why the hits do not cancel

Your friend objects. "There must be a huge number of hits, as many from the left as from the right. They cancel. The grain should stand still."

As many, but not *exactly* as many. Throw a coin a hundred times. You expect 50 heads, and you would be surprised to get 50 each time you try. You get 47, or 54. The hits on a grain are like that. In one moment a few more come from the left, and the grain jerks to the right. In the next moment it is another side, as in @fig:ato-kicks.

::: figure fig:ato-kicks {fig=p1-01-kicks-on-a-grain width=1}
A grain in a crowd of molecules at two moments. A thin arrow is the push of the hits at that place, and the thick arrow is the sum of all. The drawing is not to scale: a real grain of 1 µm is as wide as three thousand molecules of water in a row.
:::

This also tells why the small grains dance and the large ones do not. A large grain gets more hits, so left and right are more nearly equal. It is heavier too, and the water holds it back more. Perrin had a picture for it: a cork follows the waves of the sea better than a large ship does [@perrin1910]. A stone on the bottom of a glass gets hits as well, and they never move it by an amount that you could see.

## How far does it get?

Kicks from all sides push the grain here and there. Does it get anywhere? You can find out with a coin. Stand on a line. For heads take one step to the right, for tails one step to the left.

After many throws you are as likely to be on the right as on the left, so your *mean* place is where you began. But you are seldom exactly there. @fig:ato-coin-walk shows where a thousand walkers stand.

::: figure fig:ato-coin-walk {fig=p1-01-coin-walk width=1 interactive=heap-of-walkers}
Simulated places of 1000 walkers after 4, 16 and 64 throws of a coin, counted in steps from the start. Four times as many throws make the heap twice as wide, and sixteen times as many make it four times as wide. On the web page you can choose any number of throws up to 64 and see the exact shares.
:::

The heap gets wider, and it does so in a special way. To see the rule, we need a number that says how far a walker is from the start, whether to the left or to the right. The mean place is no good, because left and right cancel in it. The *square* of the place is better, because $(-3)^2$ and $3^2$ are both 9. So we ask for the mean of the square.

::: derivation der:ato-square-root (The mean square grows by one for each step)
Let $x$ be the place of a walker after some steps, and let $s$ be the next step, which is $+1$ or $-1$. The square of the new place is
$$ (x + s)^2 = x^2 + 2xs + s^2. $$

Look at the three terms on the right, and take the mean over a great many walkers.

1. The first term is the mean square before the step.
2. In the second term $s$ is $+1$ for half of the walkers and $-1$ for the other half, and the coin does not know where a walker stands. So for each place $x$ the values $+2x$ and $-2x$ come equally often. The mean is zero.
3. The third term is $(+1)^2$ or $(-1)^2$. Both are 1.

So one more step adds exactly 1 to the mean square, and @fig:ato-square-two-ways shows it for the place 3. All walkers begin at $x = 0$. After 4 steps the mean square is 4, after 16 steps it is 16, and after any number of steps
$$ \text{mean of } x^2 = \text{number of steps}. $$ {#eq:ato-mean-square}
:::

::: lean der:ato-square-root
**A computer checked this.** After $n$ throws the coin can have fallen in $2^n$ ways. Lean took one walker for each way and checked that the mean of $x^2$ over all of them is exactly $n$, for every $n$. A thousand real walkers come only near to it. Lean did not check that a grain in water moves like a walker with a coin. That is what Perrin measured.
:::

::: figure fig:ato-square-two-ways {fig=p1-01-square-two-ways width=1}
One more step from the place 3. The step back loses 5 small squares and the step forward wins 7. Half of the walkers do the one and half the other, so the mean goes from 9 to 10. Try the place 5: the loss is 9 and the gain is 11.
:::

The square root of the mean square is a distance again. We call it the *typical distance*. After 16 steps it is $\sqrt{16} = 4$ steps, and that is the bar in @fig:ato-coin-walk. After 100 steps it is 10. The walker makes a hundred steps and gets ten steps away.

A grain on a plane surface can go left and right, and also forward and back. Each direction has its own coin. The two squares add up, by the theorem of Pythagoras, and both grow evenly with the number of steps. The kicks come at a steady rate, so the number of steps grows evenly with the time. This is the law that we wanted:

> The mean square of the distance grows as the time. The typical distance grows as the square root of the time.

Compare it with a car. In four times the time a car gets four times as far. A grain gets only twice as far, as @fig:ato-car-and-grain shows.

::: figure fig:ato-car-and-grain {fig=p1-01-car-and-grain width=0.8}
A car and a grain that are both 6 µm away after 30 s. After 120 s the car is at 24 µm and the grain typically at 12 µm. The curve of the grain is steep at the start and gets flatter all the time.
:::

::: example ex:ato-grain-time (How far, and how long?)
A grain gets typically 6.0 µm away in 30 s. How far does it get in 120 s? How long does it need for 1 mm?

*How far.* The time is $120/30 = 4$ times as long. The mean square is 4 times as large, and the distance $\sqrt 4 = 2$ times:
$$ 2 \times \qty{6.0}{\micro m} = \qty{12}{\micro m}. $$

*How long.* One millimetre is 1000 µm, and that is $1000/6.0 = 167$ times as far. The time must be $167^2 = 2.8\times10^4$ times as long. That gives $2.8\times10^4 \times 30$ s, which is $8.3\times10^5$ s or about ten days.
:::

The grain needs half a minute for 6 µm and ten days for a millimetre. Kicks are a quick way to go nowhere far. This is why nobody waits for sugar to spread through a cup of tea. We stir.

::: simulation sim:ato-random-walk (Ten thousand coins) {sim=random-walk}
The program lets 10,000 walkers throw a coin for each step. After every step it writes the mean place and the mean square of the place, beside the law.

- Let them walk four times as long with `-steps 400`. Guess the typical distance first.
- Take only 100 walkers with `-walkers 100`. How far from the law is the mean square now?
- Bend the coin a little with `-right 0.55`. Now the mean place moves too. Which one wins after many steps, the drift or the spread?
:::

## Does the real grain obey?

A law for coins is one thing. We measured the middle track of @fig:ato-brownian-track with a ruler on the scan of the page, 32 dots, and took the distance between dots that are one interval apart, two apart, and so on. @fig:ato-root-of-time has the result.

::: figure fig:ato-root-of-time {fig=p1-01-root-of-time width=1}
One grain of Perrin, from our own reading of the middle track. Left, the mean square of the distance and a straight line through zero. Right, its root and the same line as a curve. The bars show how uncertain a mean from 31 intervals is. They are long for the long times, because the track has few long pieces that are separate.
:::

The typical distance is 6.1 µm for 30 s and 11.6 µm for 120 s. The ratio is 1.9, and the law says 2. From one grain we cannot ask for more. Perrin did not stop at one grain, and his many hundreds of distances follow the law closely. Look back at your second prediction from the opening. If you said 24 µm, you thought of a car.

Now weigh what the friend has to accept. The water looks still, and it is full of motion that never ends. A grain shows it, as a leaf on a tree shows the wind. The wind that moves the grain comes in *separate* hits, because a smooth stream from all sides would cancel. Still, we have not seen a molecule, and we do not know how many there are. A number would help, and the next section gets one from the same grains.

::: pitfall pit:ato-sunbeam (Dust in a sunbeam)
The dust that you see floating in a sunbeam is not dancing from the hits of molecules. Those specks are large, some ten micrometres, and the hits move them by a few micrometres in a second. What you see from your chair is moving air. Blow softly, and all of them swing to one side together.
:::

::: check chk:grains-that-never-rest
1. A walker with a coin has made 25 throws. How far is the walker typically from the start? How many throws does it take to double that distance?
2. A grain gets typically 6.0 µm away in 30 s. How far does it get in one second?
3. Somebody divides the 6.1 µm of Perrin's grain by the 30 s. "The grain moves with 0.2 µm per second," he says. Compare with the 11.6 µm in 120 s. What is wrong with the idea?
4. A friend thinks that the lamp of the microscope warms the water and stirs the grains. Which test would you propose?
:::
