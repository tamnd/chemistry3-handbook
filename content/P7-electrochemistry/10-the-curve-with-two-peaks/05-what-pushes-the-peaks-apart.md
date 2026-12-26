---
title: What pushes the peaks apart
---

The cobalt peaks stand 71 to 96 mV apart, and not 57. Three things can change a duck. Two of them push the peaks apart, and one lifts the curve.

## A resistance leans the duck {#sec:duk-resistance}

The instrument reads the potential of the disc against the tip of the reference electrode. Between the two there is liquid, and a current runs through it. So a part of the voltage is lost on the way, and it is current times resistance.

::: figure fig:duk-resistance-leans-the-duck {fig=p7-10-resistance-leans-the-duck width=1}
A fast couple without a resistance (dashed) and with 300 ohm (solid), for a peak of 0.1 mA. Where the current is large, the point is moved far. The first peak moves to the right, the second to the left. Computed.
:::

::: example ex:duk-resistance (Two hundred ohms)
A fast couple with one electron makes a peak of 0.10 mA. Between the disc and the tip there are 200 ohm. How far do the peaks stand apart?

*First peak.* $0.10\ \text{mA} \times 200\ \text{ohm} = 20$ mV. The metal is 20 mV behind what the instrument shows. So the peak seems to come 20 mV later.

*Second peak.* It is measured from zero here, so its current is about 0.07 to 0.075 mA. That makes 15 mV to the other side.

*Sum.* $58 + 20 + 15 = 93$ mV.

*Compare.* The full computation gives 103 mV. The simple sum is too small, since the scan at the metal is no longer steady: while the current climbs, the metal gets less than the pace of the instrument, and the peak becomes broad and flat.
:::

A resistance has its own mark: the shift grows with the *current*. Take less of the partner, a smaller disc or a slower scan, and it shrinks. Good instruments measure the resistance and add the lost voltage. This was done for the cobalt curves [@sheng2024]. But one never knows how much is left over.

## A current without a reaction {#sec:duk-filling}

The metal and the ions in front of it form a [[double-layer>|double layer]]. It holds charge, like two plates. To change the potential you must fill it, and the filling is a current although nothing reacts.

::: derivation der:duk-filling-current (The filling current) {lean="none: one derivative"}
*The charge.* One square metre of the layer holds a charge that grows with the potential. For a change $\mathrm{d}E$ it takes $C_\mathrm{d}\,\mathrm{d}E$. The number $C_\mathrm{d}$ is the [[double-layer-capacitance>|capacitance of the double layer]], for a smooth metal often some tens of µF for each cm². We take it as constant here.

*In time.* Divide by the time $\mathrm{d}t$. The potential changes by $v$ in a second, so
$$ j_\mathrm{fill} = C_\mathrm{d}\,v. $$ {#eq:duk-filling}

*On the way back* the potential falls, and the same current runs the other way.
:::

So the filling current lifts the way there and lowers the way back. It opens the curve like a mouth, even where no partner reacts.

::: figure fig:duk-filling-lifts-the-duck {fig=p7-10-filling-lifts-the-duck width=1}
Two curves at 5 V/s with a filling current of 0.10 mA/cm² (solid) and without it (dashed). Left: 1 mmol/L of the partner. Right: ten times less. The filling current is the same in both, but the duck is not. Computed with 20 µF/cm².
:::

Compare how the two grow. The peak goes with the *root* of the speed. The filling current goes with the *speed*. So at high speed the filling wins:

| scan speed, V/s | peak for 1 mmol/L, µA/cm² | filling, µA/cm² | filling as part of the peak |
| ------ | ------ | ------ | ------ |
| 0.1 | 225 | 2 | 1 percent |
| 1 | 711 | 20 | 3 percent |
| 5 | 1590 | 100 | 6 percent |
| 100 | 7110 | 2000 | 28 percent |

::: example ex:duk-filling (The filling of the cobalt disc)
In the cobalt curves there is a current before the couple begins. At −1.05 V it is 0.89 µA at 0.20 V/s, and 4.87 µA at 2.0 V/s. Is it a filling current?

*Test.* A filling current grows with the speed, so it would be 10 times as large. It is only 5.5 times as large. So there are two parts, one that grows with the speed and one that does not.

*Split.* The current grows by 3.98 µA while the speed grows by 1.8 V/s. That gives $3.98/1.8 = 2.2$ µF for the disc, and $2.2/0.0707 = 31$ µF/cm².

*The other part.* $0.89 - 2.2\times0.20 = 0.45$ µA do not depend on the speed. That may be a trace of another substance that reacts slowly.

*Result.* 31 µF/cm² is a common size for a double layer. The four curves between these two do not all lie on this line; they are up to 0.4 µA away from it. So take it as "about 30".
:::

## An electron that is not fast {#sec:duk-slow}

In Chapter 7 we saw couples whose electron crosses slowly. Then the metal cannot keep the balance that we have assumed. To get the same current, it needs an additional push, an [[overpotential>]]. The first peak comes later and the second one too, each on its own side.

How much, depends on a race. The crossing has a rate $k$, a speed in metres in a second; @def:btv-exchange-current is this rate times $zFc$. The walk has a speed too. In the time $\tau$ of one step of potential it covers $\sqrt{D\tau}$, so its speed is $\sqrt{D/\tau} = \sqrt{zFvD/(RT)}$. We compare them:
$$ \Lambda = \frac{k}{\sqrt{zFvD/(RT)}}. $$ {#eq:duk-race}

| $\Lambda$ | distance, mV | height of the first peak, part of the fast one |
| ------ | ------ | ------ |
| 10 | 62 | 0.99 |
| 5 | 67 | 0.98 |
| 3 | 72 | |
| 2 | 80 | 0.95 |
| 1 | 100 | 0.91 |
| 0.5 | 133 | |
| 0.1 | 271 | 0.80 |

::: figure fig:duk-slow-electron {fig=p7-10-slow-electron width=1}
The same couple with three different crossings. Fast (dashed), $\Lambda = 1$, and $\Lambda = 0.1$. The peaks move apart and get lower and broader. Computed for one electron and a symmetric hill.
:::

Look at @eq:duk-race: the *speed of the scan* is in it. So "fast" is not a property of the couple by itself. A couple may be fast at 0.1 V/s and slow at 100 V/s. If you turn the knob far enough, every electron is late. This is how one measures $k$: scan faster and faster until the peaks move, and read $\Lambda$ from the distance.

## Tell them apart {#sec:duk-tell-apart}

The cobalt distance grows from 71 to 96 mV. Is it a slow electron, or is it a resistance that the instrument did not remove in full? We computed both.

::: figure fig:duk-two-stories {fig=p7-10-two-stories width=1}
Left: the six measured distances with two computed curves, one for a slow electron with $k = 0.020$ cm/s, one for a fast electron with a resistance of 300 ohm. Both fit. Right: the same two stories with ten times less partner. Now they part. Data: Sheng and others, 2024, CC BY 4.0 [@sheng2024data]; both lines are ours.
:::

On the left the two lines differ by less than half a millivolt. With only these six numbers, no one can choose. *A curve that fits is not yet an explanation.*

But the stories are not the same. A resistance needs current. With ten times less partner the current is ten times smaller, and so is the lost voltage. The distances would go back to between 59 and 62 mV. A slow electron does not ask how many others there are. Its distances would stay at 71 to 96 mV. So one more measurement would decide. It is not in the files that we have. The authors call the couple "quasi-reversible if not completely reversible" [@sheng2024]. These words leave room for both.

Here is a short plan for any duck that is too wide:

1. Take ten times less partner. Does the distance shrink? Then it was a *resistance*.
2. Scan slower. Does the distance come down to 57 mV? It does so for both reasons, but it tells you where the couple may be called fast.
3. Take a couple that is known to be fast, such as ferrocene, in the same cell. If its peaks are too far apart as well, look at the cell and not at your substance.
4. Record one curve without the partner. What you see then is *filling*, and you may subtract it.

::: figure fig:duk-check-which-reason {fig=p7-10-check-which-reason width=1}
For question 3. Three couples, each with three measurements. The numbers are invented.
:::

::: check chk:what-pushes-the-peaks-apart
1. A cell has 150 ohm between the disc and the tip. The first peak is 40 µA high. By how many millivolts is it shifted?
2. You scan 100 times faster. By which factor does the peak grow, and by which factor does the filling current grow?
3. Look at @fig:duk-check-which-reason. Which couple has a resistance, which has a slow electron, and which has mainly a filling current?
4. A couple has $\Lambda = 5$ at 0.1 V/s. At which speed is $\Lambda = 1$?
:::
