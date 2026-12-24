---
title: Charge without a reaction
---

A plate of platinum stands in water with a little salt. A second, large electrode closes the circuit. You wait until no current flows. Then you push the voltage of the plate up by 50 mV and hold it there. A current jumps up, and it falls. After a few thousandths of a second it is gone, and nothing on the plate has changed. No metal dissolved, and no gas came. Where did the charge go?

## A current that ends {#sec:lay-a-current-that-ends}

Follow it from both sides. In the wire, electrons leave the plate. The plate now lacks some electrons, so it is positive. In the water, minus ions walk towards the plate and plus ions walk away from it. They stop near the metal, because nothing takes them on. A perchlorate ion does not give its electron away at this voltage. So on one side of the border there is a plus charge, and on the other side the same amount of minus charge. *Not one electron has crossed the border.*

::: figure fig:lay-charge-without-reaction {fig=p7-04-charge-without-reaction width=1}
The same half a millisecond three times. Left: the cell. Middle: the border with the charge on both sides. Right: the current, which jumps up and fades. Computed for 10 ohm and 20 µF.
:::

An ammeter in the wire shows a real current all the same. Electrons move in the metal and ions move in the water, and in between a charge builds up on both sides. You know this from a capacitor in a circuit of wires. There, too, a current flows although nothing crosses the gap.

::: figure fig:lay-no-electron-crosses {fig=p7-04-no-electron-crosses width=1}
The border before the step and after it. Four electrons left through the wire. Two minus ions came to the wall, and two plus ions left it. The ions wear their water. Not to scale.
:::

::: definition def:lay-double-layer (Double layer) {lean="none: a definition"}
The charge at the skin of an electrode, together with the ions in front of it that carry the opposite charge, is the **double layer**. Call the charge on the metal, for each unit of surface, $\sigma$. The layer in the water has the charge $-\sigma$.

The slope of this charge against the potential of the electrode is the **capacitance of the double layer**:
$$ C_\mathrm{d} = \frac{\mathrm{d}\sigma}{\mathrm{d}E}. $$ {#eq:lay-capacitance}
Its unit is F/m². Electrochemists use µF/cm², and 1 µF/cm² is 0.01 F/m².
:::

The definition takes the slope, and not charge divided by voltage. For a capacitor of film both are the same number. Here they are not, because the slope changes with the voltage. This change is the subject of the chapter.

## How little, and how close {#sec:lay-how-little}

::: example ex:lay-field (A strong field)
How large is the field in the layer when 0.5 V lies across 0.3 nm, the size of one molecule of water?

*Solution.* $0.5/(0.3\times10^{-9}) = \qty{1.7e9}{V/m}$.

*What would it take in the room?* To make the same field between two plates 1 cm apart, you would need 17 million volts.
:::

This is why chemistry happens at electrodes. No machine in a laboratory gives such a field over a wide gap. A small cell gives it for nothing, because its gap is so narrow. A field of this strength pulls at each bond that stands in it. Chapter 7 makes a law of it.

And the charge? With 20 µF/cm², a step of 0.1 V brings 2 µC onto each square centimetre. That is one electron for each 8 nm² of the surface. About a hundred atoms of the metal share one electron more or less. The strongest field in the house belongs to a small charge.

## How long it takes {#sec:lay-how-long}

The ions must walk to the wall through water, and water has a resistance $R$. A capacitor that fills through a resistance needs the time $RC$. In this time the current falls to 37 percent, and after five of these times less than 1 percent is left:
$$ I = \frac{\Delta E}{R}\,\mathrm{e}^{-t/(RC)}. $$ {#eq:lay-fade}
Here $C$ is the capacitance of the whole surface, so $C = C_\mathrm{d}A$.

::: example ex:lay-how-fast (Two tenths of a millisecond)
A plate of 1 cm² has 20 µF. The water between the electrodes has 10 ohm. How long does the layer need?

*Solution.* $RC = 10 \times 20\times10^{-6} = \qty{0.2}{ms}$. After 1 ms the layer is full.

*First and last current.* A step of 50 mV starts with $0.050/10 = \qty{5}{mA}$. After 1 ms 0.03 mA is left.
:::

A reaction behaves in another way. If the plate stood in a solution where something gives its electrons away, the current would not go to zero. It would settle at the speed of the reaction. So the first test is to wait (@fig:lay-filling-or-reacting).

::: figure fig:lay-filling-or-reacting {fig=p7-04-filling-or-reacting width=1}
Two currents after the same step of 50 mV. One fills a layer and ends. The other has the same beginning, and then it goes on because electrons cross the border. The steady part of 1 mA is invented. Computed.
:::

There is a second test for a voltage that you move slowly. Raise $E$ with the steady speed $v$, in volts for each second. The charge that the layer needs for each volt is $C$, so the filling current is
$$ I = C\,v. $$ {#eq:lay-scan}
Move twice as fast, and the filling current is twice as large. Turn round, and it changes its sign. A slow reaction does not care how fast you move the voltage. In Chapter 10 this line will lie under each curve.

::: figure fig:lay-check-which-current {fig=p7-04-check-which-current width=1}
Three traces for the question below. In each one the voltage goes up at 10 mV/s and then at 40 mV/s, and the current is drawn against the time. Invented numbers.
:::

::: check chk:charge-without-a-reaction
1. Look at @fig:lay-check-which-current. In which trace is a layer filled, in which one does a reaction run, and in which do both happen?
2. A friend says: "A current went through the cell, so by the law of Faraday something must have formed." Which word is wrong?
3. You make the plate twice as large. The resistance of the water falls to a half. What happens to the time $RC$?
4. The label of a film capacitor can say 250 V. No layer at a metal in water ever gets such a label. Can you guess why? (We come back to it at the end.)
:::
