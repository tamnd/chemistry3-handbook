---
title: A Wall That Compares
---

## Two faces {#sec:sen-two-faces}

Begin with a wall that lets one kind of ion through and no other. On the left there are many of these ions, on the right there are few. What happens?

Ions wander from the left to the right, because more of them hit the wall there. Each one takes its charge along. So the right side gets a little positive, and the left side stays a little negative. This pushes the next ion back. Very soon the push of the voltage is as strong as the push of the crowd, and nothing more moves on the whole.

::: figure fig:sen-two-faces-of-a-wall {fig=a3-11-two-faces-of-a-wall width=1}
Ten ions on one side and one on the other. The open circles are their partners. A few more ions have crossed: they are the plus signs at the right face, and the minus signs are the partners that stay behind. The voltage over the wall now holds the others back.
:::

How large is this voltage? You know the law. For a factor of ten between the two sides it is 59.16 mV at 25 °C, for an ion with one charge (@law:ele-nernst). It does not ask *how many* ions there are. A hundred against ten gives the same voltage as ten against one. A wall answers to a ratio.

The skin of a glass bulb is a little different: hydrogen ions sit down on both faces and do not cross (@sec:wal-bulb). The result is the same. Each face has a voltage of its own, and the meter sees the difference.

::: definition def:sen-ion-selective (Ion-selective electrode) {lean="none: the name of a part"}
An **ion-selective electrode** is an electrode with a membrane that answers mainly to one kind of ion. On its inner side the activity of this ion stays the same. So the voltage over the membrane tells the activity on its outer side.
:::

The membrane can be a glass, a crystal or a piece of plastic with an oily liquid in it (@sec:elc-doors). The glass bulb for pH is the oldest one and the most used.

::: example ex:sen-lemonade-against-seven (The lemonade)
The liquid in the bulb has pH 7.00, and the lemonade has 3.10. What does the glass compare, and which voltage comes out at 25 °C?

The pH differs by 3.90. So the lemonade has $10^{3.90} = 7{,}900$ times as many hydrogen ions for each litre as the liquid inside. The voltage is $3.90 \times 59.16 = 230.7$ mV.

*Look at the size.* This is a sixth of a small battery, and it comes from a ratio of almost eight thousand. The logarithm makes a small number from a large one. We shall pay for this.
:::

## Why there are two electrodes {#sec:sen-floor}

A voltage is a difference. Nobody can measure "the voltage of the lemonade", in the same way as nobody can say how high a hill is without saying above what (@fig:sen-why-two-electrodes).

::: figure fig:sen-why-two-electrodes {fig=a3-11-why-two-electrodes width=1}
A height needs a floor. If the floor sinks by one step, the hill seems to grow by one step, and nobody sees it in the number.
:::

So a second electrode has to be in the same cup, and it must not care what the cup holds. A silver wire with a coat of silver chloride stands in a strong solution of potassium chloride, and a small opening lets this solution touch the sample (@sec:sit-stores). Inside the bulb there is such a wire too. In most sticks both electrodes are in one tube, one around the other.

::: figure fig:sen-inside-an-electrode {fig=a3-11-inside-an-electrode width=1}
A stick in section. The number in the box is a sum of all that lies between the two wires. Only one part should change when you go to another cup: the outer face of the glass.
:::

Follow the way from one wire to the other. There are the coat of the first wire, the liquid inside, the two faces of the glass, the sample, the small opening and the coat of the second wire. The meter adds all these steps. We want one of them. The others must keep still, and we put them all into one constant.

::: law law:sen-slope (What an electrode answers) {lean="none: a law of nature; its reason comes in P7"}
For an ion with the charge number $z$ and the activity $a$ the voltage of an ion-selective electrode against its reference is
$$ E = K + \frac{RT \ln 10}{zF}\,\log_{10} a . $$ {#eq:sen-slope}
The constant $K$ holds everything that should stay the same. The factor before the logarithm is the slope: 59.16 mV for $z = 1$ at 25 °C, 29.58 mV for $z = 2$, and $-59.16$ mV for $z = -1$.
:::

The sign has a meaning. More positive ions make the voltage go up. More negative ions make it go down (@fig:sen-slope-of-three-ions). For the pH the line falls, because a high pH means few hydrogen ions.

::: figure fig:sen-slope-of-three-ions {fig=a3-11-slope-of-three-ions width=1}
Three perfect electrodes at 25 °C. Each line has its own constant, chosen by us so that they meet. A step of ten in the activity is 59 mV up for potassium, 30 mV up for calcium and 59 mV down for fluoride.
:::

## Where are the five boxes? {#sec:sen-five-boxes}

Every instrument of this volume has a source, a sample, a selector, a detector and a number. Look for them here, and one is missing.

There is no lamp and no gas that carries the sample. The *sample itself* pushes: its ions make the voltage. So the first two boxes are one. The *selector* is the skin of the membrane. The *detector* is the meter, and we open it in @sec:sen-divider. The *number* is made with a scale that you set yourself.

This is why such an instrument is small, cheap and runs for a year on a battery. It has a price. With a lamp you can shine brighter when the signal is weak. Nobody can ask a cup of water to push harder.

::: check chk:sen-which-line
Use @fig:sen-check-which-line. Three electrodes stand in solutions of their own ion.

1. Which line belongs to calcium? How do you know?
2. Which line belongs to an ion with a negative charge?
3. The membrane of an electrode for potassium has the same solution on both sides. Which voltage lies over it?
4. A friend says: "The stick counts the hydrogen ions." What does it do?
:::

::: figure fig:sen-check-which-line {fig=a3-11-check-which-line width=1}
For @chk:sen-which-line. Voltage against activity for three electrodes, a model.
:::
