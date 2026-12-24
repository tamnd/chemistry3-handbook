---
title: A nerve at rest and awake
---

A squid shoots water out behind it and is gone. The order to do so runs along a few thick nerve fibres [@wikipediasquid2026]. For the squid they are a way to be fast. For people who study nerves they were a gift, because one can put a thin glass tube *into* such a fibre.

This section reads one paper [@hodgkin1949]. It was an experiment on tissue of an animal, long ago and in a laboratory. We use its numbers, and nobody repeats it for this book. Nobody puts a wire on a person or an animal for it either.

## The numbers {#sec:wal-numbers}

::: figure fig:wal-squid-numbers {fig=p7-08-squid-numbers width=1}
The ions inside the fibre and in sea water, as the authors used them [@hodgkin1949], and the voltage at which each ion would stop. The last column is computed for 21 °C.
:::

Sea water is saltier than blood, so all numbers are larger than those of the cell in the last section. But the pattern is the same: potassium is crowded inside, sodium outside. Potassium has its balance at −90 mV and sodium at +47.

The authors measured three voltages, always inside minus outside. The values are means of fifteen fibres.

| state | read, mV | ratio $P_{\ce{K}} : P_{\ce{Na}} : P_{\ce{Cl}}$ | computed, mV |
| ------------ | ------------ | ------------ | ------------ |
| at rest | −48 | 1 : 0.04 : 0.45 | −60 |
| top of the signal | +40 | 1 : 20 : 0.45 | +38 |
| lowest point after it | −62 | 1.8 : 0 : 0.45 | −75 |

Read the ratios from line to line. At rest sodium crosses 25 times less easily than potassium. At the top of the signal it crosses 20 times *more* easily. The ease of sodium has grown by a factor of 500, and the wall that chose potassium now chooses sodium. A moment later sodium is locked out, and potassium has more doors than at rest.

::: figure fig:wal-one-number-changes {fig=p7-08-one-number-changes width=1}
A signal made of a changing wall. Above: the ease of sodium and of potassium in time, an invented course between the ratios of the paper. Below: the voltage that @eq:wal-goldman gives at each moment. The concentrations are the same all the time.
:::

*The first change is the whole idea.* Open the doors for sodium, and the voltage runs from the neighbourhood of one balance to the neighbourhood of the other. Shut them, and it runs back. No concentration has to change for it.

## How good is the agreement? {#sec:wal-how-good}

Two of the three computed values miss by 12 or 13 mV. Look for the reason before you call it a bad theory.

*The contact.* The glass tube in the fibre held sea water. Where sea water touches the liquid of the fibre, there is a junction of two liquids (@der:sit-junction). It has a voltage of its own, and the meter shows the sum. The authors could not measure it. They say that 11 mV would explain the rest, and that a rough estimate gives 14. With 11 mV more negative readings the three values would be −59, +29 and −73. Now the rest and the lowest point fit, and the top does not.

*The height.* The height of the signal, from rest to the top, is free of this trouble, because the junction drops out of the difference. The meter says 88 mV and the equation 98.

*The ratios.* Where do they come from? The authors tried numbers until the equation fitted. So the table does not test the equation. A test needs new water. You do it in the data lab, with nine waters.

Hodgkin and Katz call the equation "no more than a rough approximation". Take them at their word: the model explains the direction and the size, and it does not explain the last ten millivolts.

## Doors with a gate {#sec:wal-gate}

How can a wall change its mind in a tenth of a millisecond? The doors are large molecules, called [channels]{.idx}. Some are open all the time. Others have a part that shuts the hole, and this part carries charge. If the voltage of the wall changes, the strong field of @sec:wal-field pushes the charged part to another place, and the door opens.

::: figure fig:wal-channel-with-a-gate {fig=p7-08-channel-with-a-gate width=1}
A door for sodium in the wall, shut at rest and open during a signal. A sketch: the shape and the number of charges are invented.
:::

Now see what follows. A small push makes the inside a little less negative. Some doors for sodium open. Sodium comes in and makes the inside still less negative, so more doors open. The change feeds itself, like a fire. The authors' records rise by 630 V in each second at the steepest place. At this speed the whole height takes 0.14 ms.

The paper of 1949 did not see doors. It saw voltages in different waters, and concluded that sodium must cross more easily for a moment. What a door looks like is a story for the volumes on the living cell.

## The signal moves on {#sec:wal-moves-on}

Each place of the fibre has neighbours. Where the inside has become positive, charge spreads along the salt water inside to the next place. There it makes the inside less negative, and the doors there open. So the signal runs along the fibre, and each place makes it anew. This is why it does not get smaller on its way.

In a fibre of half a millimetre a signal goes about 25 m in a second [@wikipediasquid2026]. That is fast for a wave of doors and slow for electricity. No ion travels with the signal. Each one goes a few nanometres, through the wall.

::: figure fig:wal-signal-moves-on {fig=p7-08-signal-moves-on width=1}
The voltage along a fibre at four moments, one millisecond apart. The shape is the invented signal of @fig:wal-one-number-changes, and it moves with 25 m/s. The ions themselves cross only the wall.
:::

## What one signal costs {#sec:wal-one-signal}

Count once more, now with the capacitance that the authors use for the fibre, 1.5 µF/cm². For 88 mV the charge is $1.3\times10^{-7}$ C on each square centimetre, and that is $1.4\times10^{-12}$ mol of ions.

::: figure fig:wal-ions-of-one-signal {fig=p7-08-ions-of-one-signal width=1}
The sodium that must come in for one signal of 88 mV, for a thick and for a thin fibre. The thin one is computed with the same capacitance. Measured flows are larger, because some potassium goes out while sodium still comes in.
:::

In the thick fibre the sodium inside grows by 0.0001 mmol/L, from 72 mmol/L. It would take about 300,000 signals to use up a tenth of its potassium. So a nerve with a dead pump would go on for a long time. This number is a lower limit for the ions, because the two flows overlap. In the thick fibre of a cuttlefish, a relative of the squid, one signal cost 3.7 picomoles for each square centimetre of the wall, and not 1.4 [@wikipediasquid2026].

The thin fibre is another matter. It has much wall and little water. In a fibre of one thousandth of a millimetre each signal changes the potassium by one part in 6,000, and after some hundred signals the pump has to have done its work.

*Main idea.* At rest the wall lets mostly potassium through. In a signal it lets mostly sodium through. The voltage follows the doors, and the concentrations hardly notice.

::: check chk:a-nerve-at-rest-and-awake
1. The fibre lies in water with half of the sodium. What do you expect for the rest, and what for the top of the signal?
2. All doors for sodium open, and the ones for potassium shut completely. Which voltage is the highest that the signal could reach?
3. "The signal is an electric current that runs along the nerve as in a wire." Give two reasons against it.
4. Why is the height of the signal a safer number than the voltage at rest?
:::

Salt water, a gel, a nerve: all soft and wet. The last wall of this chapter is hard, and you may have used it already.
