---
title: Narrower Than the Machine
---

## A machine looks through a window {#sec:wid-window}

No machine sees one colour. It sees a slice. When it says "here is the light at 6377.4 cm⁻¹", it has collected the light from a small piece of the scale around this number, much from the middle of the piece and less from its edges. We call this piece its *window*. Then the machine moves the window along and collects again.

If the window is much narrower than the line, all is well. If it is wider, the window holds the dark middle of the line and at the same time the bright ground on both sides. The machine cannot take them apart. It adds them up, and the line comes out low and broad (@fig:wid-smear).

::: figure fig:wid-smear {fig=p5-10-machine-smears width=1}
The light behind a tube, the window of a machine at three places, and what the machine writes down. The line is 0.13 cm⁻¹ wide and the window 0.25 cm⁻¹. Calculated.
:::

This is the case that people have in mind when they say that a width is the fault of the machine. Now it is the fault of the machine. You can tell it from the other three by one test: look at a line of which you know that it must be thin, such as one of a gas at low pressure. If it comes out as wide as the others, you are looking at your window.

::: example ex:wid-coarse-machine (A true height of 1)
A line is 0.13 cm⁻¹ wide, and its middle takes 90 percent of the light. The absorbance is 1. You look at it with a window of 0.25 cm⁻¹. What do you read?

**Solution.** This needs a sum over the window at each place, and a small program does it. The result: the machine shows a height of 0.40 and a width of 0.31 cm⁻¹. The area is 0.82 of the true one.

*So the height lost 60 percent and the area only 18.* Why did the area lose anything? Because the window mixes *light* and not absorbance. In the middle, where nearly everything is black, a small part of the bright ground slips into the window, and it weighs more than it should. For a weak line this does no harm. If the true height is 0.1, the area comes out right to about 2 percent, although the height still drops to a half.
:::

The laboratory of 2002 saw this too. The same gas, the same tube, three ways to look [@gilbert2002, page 1]:

| Window | Window in cm⁻¹ | Largest depth, measured | Depth, our calculation |
| --- | ---: | ---: | ---: |
| a laser, far narrower than the line | 0 | 18 % | 18 % |
| 0.05 nm | 0.20 | about 14 % | 12 % |
| 0.1 nm | 0.41 | about 9 % | 8 % |

A reader of the last row would say that the gas takes 9 percent, and would be wrong by a factor of two. Our own numbers are a little too low in the two lower rows. We took a window with the shape of Gauss, and we do not know the real shape. The pressure in their tubes was also known to a fifth only.

::: figure fig:wid-seen-true {fig=p5-10-seen-against-true width=1}
The height that a machine shows, against the true height. The line is 0.13 cm⁻¹ wide. The dashed line is a perfect machine. Calculated.
:::

@fig:wid-seen-true is the reason why the straight line of Beer and Lambert bends for a gas. In A1 you learn the law for solutions, where a band is broad and any machine is sharp enough. A gas line is often narrower than the window. Then the height does not grow in step with the amount, and a straight line through the first two points tells you a wrong story about the third.

## Black in the middle {#sec:wid-black-middle}

Take a perfect machine now. Is there still a way to be fooled? Yes. Put more and more molecules in the way, without changing the width. The middle gets darker, until no light is left there. After that it cannot get any darker (@fig:wid-black).

::: definition def:wid-saturated-line (Saturated line)
A **saturated line** is a line whose middle takes practically all the light. More molecules then change its sides only.
:::

::: figure fig:wid-black {fig=p5-10-black-in-the-middle width=1}
The light that gets through, for five amounts of the same gas. From one curve to the next the amount grows three times. Calculated for a line with the shape of Lorentz.
:::

A saturated line has a flat, black floor, if the machine is sharp. With a blunt machine you do not see the floor. You see a harmless hill of a modest height, and nothing in it warns you. This is the worst case of the chapter, and you will meet it in the data lab.

What happens to the *missing light*, added up over the whole line? As long as the line is weak, twice the molecules take twice the light. Once the middle is black, new molecules find light only at the sides. For a line with the shape of Lorentz the missing light then grows with the root: four times the molecules, twice the light. For a line with the shape of Gauss it nearly stops, because this shape has no wings (@fig:wid-growth).

::: figure fig:wid-growth {fig=p5-10-area-grows-slower width=1}
The light that a line takes, added up over the whole line, against the amount of the gas. Both scales are logarithmic. The two lines have the same width and different shapes. Calculated.
:::

Astronomers call this a *curve of growth*. They need it, because the light of a star goes through a long way of gas, and nobody can make the way shorter.

In a laboratory there is a better way out: *take a weaker line*. Carbon monoxide has many. The line at 6377.4 cm⁻¹ belongs to the step from the ground to the third shaking state, which Chapter 2 calls nearly forbidden. For one molecule it takes 23,000 times less light than its twin in the first step [@exomolco]. On the 80 cm of the measurement the twin would be black, and nobody could read a width or an amount from it. The weak line shows 18 percent. A forbidden line is not always a bad line.

## Which number is safe? {#sec:wid-which-number}

Four numbers can be read from a line: its place, its height, its width and its area. Which of them can you trust?

::: remark rem:wid-what-survives (What survives)
The place of a line survives nearly everything. The area of a *weak* line counts the molecules, with a sharp and with a blunt machine, in a pure gas and in a mixture. The height counts them only when neither the width nor the window changes. In a saturated line no simple number counts them any more.
:::

The place survives only *nearly*, because meetings also push a line a little to the side. For the line of the opening this is 2 pm at 133 kPa, a twentieth of its width [@swann2002].

::: check chk:wid-which-number-is-safe
@fig:wid-check-safe has six cases. In each one somebody wants to know how many molecules are in the way. Put a hook where the number is right and a cross where it is not.
:::

::: figure fig:wid-check-safe {fig=p5-10-check-which-number-is-safe width=1}
Three kinds of line and two numbers that can be read from each of them.
:::

## Which reason wins? {#sec:wid-which-wins}

You have four reasons now. Which one do you see? Ask two questions first: how high is the line on the scale, and how high is the pressure? @fig:wid-map has the answer for a small molecule in a warm room.

::: figure fig:wid-map {fig=p5-10-which-reason-wins width=1}
A map of the reasons. To the right the line stands higher on the scale, and upwards the pressure grows. Calculated for carbon monoxide at room temperature, with the measured growth of one line taken for all. The window is an example of 0.1 cm⁻¹.
:::

Below the slanted line the molecules fly undisturbed, and motion wins. Above it the crowd wins. Under the level line the gas is narrower than a window of 0.1 cm⁻¹, and what you see is your machine. The life of the state is nowhere on this map, because for molecules in their lowest electronic state it never wins. It wins when a state ends in a hurry: when the molecule falls apart, or when the lifted electron finds a quick way down. Those are the wide lines of Chapters 8, 9 and 11.

And in a liquid? There a molecule is pushed all the time, and each neighbourhood is a little different, so each molecule has a slightly different place on the scale. That makes a line some ten wavenumbers wide, and hides the turning altogether. It is why the infrared spectra of A2 have bands and no combs.

::: figure fig:wid-widths {fig=p5-10-widths-of-this-book width=1}
Twelve lines and their widths, from the finest to the broadest. The word on the right names the reason that wins. The widths are calculated, apart from the one that is marked as measured.
:::
