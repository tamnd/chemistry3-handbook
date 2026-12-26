---
title: How Fine Is Fine?
---

## When two ions are two hills {#sec:msp-two-hills}

A hill has a width. Not all ions of one kind arrive in the same nanosecond, and rods let a small range pass. You know the number for it (@def:mas-resolving-power). It is the mass divided by the width of the hill at half its height:

$$ R = \frac{m/z}{\Delta(m/z)} . $$ {#eq:msp-resolution}

Take two ions with the same whole number 195. One is caffeine with its proton, $\ce{C8H11N4O2+}$, with 195.0877. The other has the formula $\ce{C9H15N4O+}$, with 195.1240. It has one O less and one $\ce{CH4}$ more. On a balance of whole numbers these two parts weigh the same, 16 and 16. In truth they differ by 0.036.

::: figure fig:msp-one-hill-or-two {fig=a3-10-one-hill-or-two width=1}
Two ions of equal amount, 0.036 apart, computed for three values of the resolution. The thin lines are the two hills by themselves, and the thick line is what the instrument draws.
:::

With $R = 1000$ a hill at 195 is 0.2 wide. You see one hill in the middle, and nothing tells you that there are two ions. With 5,000 it is 0.039 wide, and a small dip begins to show. With 20,000 there are two hills with a clean valley.

::: example ex:msp-seven-tenths (How good must the clock be?)
Caffeine flies for 7.110 µs (@ex:msp-flight-of-caffeine). How wide may its hill be in *time*, if the resolution is to be 5,000?

The mass goes with the square of the time. So a small relative change of the time gives twice this change in the mass:
$$ \frac{\Delta m}{m} = 2\,\frac{\Delta t}{t} , \qquad R = \frac{t}{2\,\Delta t} . $$
This gives $\Delta t = 7110/(2 \times 5000) = 0.71$ ns.

All that spreads the ions counts here: the gate, the push, the detector and the clock. The mirror of @sec:msp-mirror took away 35 ns, and without it the 0.7 ns are out of reach.
:::

## The place and the width {#sec:msp-place-and-width}

*Resolution* and *exact mass* are two things, and people often mix them. The width says if two ions are seen as two. The place says where the middle of a hill is, and it can be found much better than the width. In the record of caffeine at the middle energy the setting for the resolution is 7,500. At 195 a hill is then about 0.03 wide or less. But the place is given as 195.0877, and this is the computed value in all digits [@eawagcaffeine].

There is a condition. The hill must belong to *one* ion. If a second one hides in it, the middle lies somewhere between the two. You get four decimals, and they are wrong. No warning comes from the screen, except perhaps that the hill is a little too wide.

::: example ex:msp-a-place-between-two (A fine number for nothing)
One hill holds 70 percent caffeine (195.0877) and 30 percent of the other ion (195.1240), and the instrument has $R = 1000$. Where is its middle?

At $0.7 \times 195.0877 + 0.3 \times 195.1240 = 195.0986$. This is 0.011 too high, or 56 parts in a million. An instrument that can find a place to 3 parts in a million prints 195.0986 with a good conscience. No formula near caffeine fits it, and the search begins at the wrong place.
:::

## What no mass can tell {#sec:msp-same-mass}

Now let the instrument be perfect. It has no width, and all decimals are right. Then you know the formula, if you know which elements to allow (@sec:mas-exact-mass). Do you know the substance?

::: figure fig:msp-same-mass-many-names {fig=a3-10-same-mass-many-names width=1}
Substances of a kitchen that share one formula. Their masses are the same in all decimals.
:::

Glucose and fructose are in honey, and galactose is a part of the sugar of milk. They have the same atoms, 6 C, 12 H and 6 O, in another order. The scent of a banana and a scent of pear drops share the formula $\ce{C7H14O2}$ [@wikipediaester2026]. The mass is the same, because the atoms are the same. More decimals do not help. They are the same number.

So what can help? The way through a column (Chapter 9), because the two leave it at different times. Or a hammer: break the ion, and look at the pieces. The next section does this.

::: check chk:msp-tells
Fill in @fig:msp-check-what-mass-tells. For each line say what you know at the end: a name, a formula, or neither.

1. A line at 195 from rods.
2. A hill at 195.0877 ± 0.0004, and nothing else.
3. The same hill, and pure caffeine leaves the column at the same time.
4. A hill at 195.0877 that is twice as wide as all others.
:::

::: figure fig:msp-check-what-mass-tells {fig=a3-10-check-what-mass-tells width=1}
For @chk:msp-tells. Copy the table and fill in the last column.
:::

## Rods, tube or trap {#sec:msp-analysers}

There is a third kind of analyser that you will meet often. It is a trap. The ions circle around a spindle and swing along it, many thousand times. Their charge makes a tiny current in the wall, and the instrument reads the *frequency* of the swing from it. A frequency can be counted exactly if you wait long enough. The records of our caffeine come from such a trap.

::: figure fig:msp-analysers-side-by-side {fig=a3-10-analysers-side-by-side width=1}
Three analysers side by side. The numbers are typical values from general pages [@wikipediamassspectrometry2026; @wikipediaorbitrap2026] and from this chapter, and a single instrument can be far away from them.
:::

Which one is the best? The question has no answer without a task. For one known substance in ten thousand samples you want something cheap and strong that watches one ion: rods. For an unknown one you need all ions and the exact mass: a tube or a trap. In a trap you pay with time. Twice the resolution costs twice the waiting, and behind a column the substance is gone after some seconds.

All of them give you $m/z$, and all of them have the limits of this section. No money buys a name from a mass.
