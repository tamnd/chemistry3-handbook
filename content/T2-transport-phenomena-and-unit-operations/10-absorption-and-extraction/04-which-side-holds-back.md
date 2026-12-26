---
title: Which side holds back?
---

The tower of the last section is 3.8 m high, and that is too high for the hall. The height of one unit must come down. You can break up the water into finer streams, or you can make the gas swirl. Which of the two is worth the money?

## Two films in every slice {#sec:abx-two-films}

The two still films of @sec:mfx-two-films lie on every wet ring. Now both sides flow, so nobody knows how thick the films are. Write the measured coefficients in their place: $k_\mathrm{g}$ for the film of gas and $k_\mathrm{w}$ for the film of liquid, in the place of $D_\mathrm{g}/\delta_\mathrm{g}$ and $D_\mathrm{w}/\delta_\mathrm{w}$. Then @eq:mfx-two-films says
$$ \frac{1}{k_\mathrm{o}} = \frac{1}{k_\mathrm{g}} + \frac{1}{s\,k_\mathrm{w}} . $$ {#eq:abx-overall}
On the left stands the whole resistance, seen from the gas. On the right stand the resistance of the gas film and the resistance of the liquid film. The solubility ratio $s$ is in the second one. A gas that water holds firmly has a large $s$, and then the liquid film hardly counts.

How does $s$ go with the $K$ of the picture? Both say the same thing, one in concentrations and one in shares. A cubic metre of water has 55,300 mol, and a cubic metre of gas at 25 °C and 1 bar has 40.3 mol. So $s = 1370/K$ there. The $K$ of 1.2 is an $s$ of 1,140.

## Three gases, one tower {#sec:abx-three-gases}

::: example ex:abx-side (Ammonia, carbon dioxide and oxygen)
In a tower with rings let $k_\mathrm{g}$ = 0.02 m/s and $k_\mathrm{w}$ = 1.0 × 10⁻⁴ m/s. These are our round numbers, the same for all three gases. At 25 °C $s$ is 1,460 for ammonia, 0.84 for carbon dioxide and 0.032 for oxygen [@sander2023]. Which film holds back?

*The film of gas* has the resistance $1/0.02 = 50$ s/m for each of the three.

*The film of water:*

| Gas | $s$ | $1/(s\,k_\mathrm{w})$ in s/m | Share of the water |
| --- | ---: | ---: | ---: |
| ammonia | 1,460 | 6.8 | 12 percent |
| carbon dioxide | 0.84 | 11,900 | 99.6 percent |
| oxygen | 0.032 | 310,000 | 99.98 percent |

*The whole.* For ammonia $k_\mathrm{o} = 1/(50 + 6.8) = 0.018$ m/s. For carbon dioxide it is $1/11{,}950 = 8.4\times10^{-5}$ m/s, two hundred times less.

*Look back.* For ammonia you could double $k_\mathrm{w}$ and gain only 6 percent. Double $k_\mathrm{g}$, and you gain 79 percent. For carbon dioxide it is the other way round.
:::

::: figure fig:abx-two-sides-three-gases {fig=t2-10-two-sides-three-gases width=1}
The share of the water film in the whole resistance, against the solubility ratio, for the round numbers of @ex:abx-side. At $s$ = 200 the two films are equal. Three gases sit at three places of one curve. Computed.
:::

The curve of @fig:abx-two-sides-three-gases has a border at $s = k_\mathrm{g}/k_\mathrm{w}$, here 200. Far to its left the water decides, and far to its right the gas. Most gases lie far from the border, so in most cases one side has nearly all of the resistance. *One look at $s$ tells you where to put your money.*

## Drops or bubbles {#sec:abx-spray-or-bubble}

A machine can stir one side well and the other side badly (@fig:abx-spray-or-bubble).

::: figure fig:abx-spray-or-bubble {fig=t2-10-spray-or-bubble width=1}
On the left, a spray: small drops fall through the gas. The gas flows round them all the time, and the water inside a drop is nearly still. On the right, a tank with bubbles: the water flows round them, and the gas inside is nearly still.
:::

- *Drops in a gas.* The gas sweeps past the drops, and its film is thin. Inside a drop the water hardly moves. This is good when the *gas* holds back, as with ammonia.
- *Bubbles in a liquid.* The water sweeps past the bubbles, and its film is thin. This is good when the *water* holds back, as with oxygen. A fish tank does it.
- *Rings* lie between the two. The water runs as a skin and is mixed again wherever two rings touch.

There is one more way to help the water film. Give the water something that *reacts* with the gas. Then the gas is used up close to the boundary, and the way through the film gets shorter. That is the subject of the next section, and Volume T6 computes it.

Whatever the side is, more surface helps, because $a_\mathrm{p}$ counts for both. Smaller rings have more surface. Why not fill the tower with sand, then? Section 10.6 has the answer.

::: check chk:which-side-holds-back
1. In a tower the resistance of the gas film is 50 s/m and that of the water film is 5,000 s/m. By how many percent does the flux grow if the gas flows so fast that its film gets half as thick?
2. A gas has $s$ = 5,000. Would you use a spray or bubbles?
3. For carbon dioxide $k_\mathrm{o}$ is two hundred times smaller than for ammonia. Name two ways to keep the tower from being two hundred times as high.
:::
