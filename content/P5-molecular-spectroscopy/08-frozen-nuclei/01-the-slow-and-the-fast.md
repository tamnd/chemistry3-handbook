---
title: The Slow and the Fast
---

Two clocks run in this chapter. One belongs to the light and one to the nuclei. We read both of them, and then we know how to draw the arrow.

## Two clocks {#sec:fcp-two-clocks}

::: example ex:fcp-two-clocks (Green light and iodine)
Light of 540 nm is green. *How long is one wave of it, in time?* Light goes $2.998 \times 10^{8}$ m in a second, so one wave passes in
$$ t = \frac{\lambda}{c} = \frac{540\times10^{-9}\;\mathrm m}{2.998\times10^{8}\;\mathrm{m\,s^{-1}}} = \qty{1.80e-15}{s} = \qty{1.80}{fs}. $$

*How long does the bond of $\ce{I2}$ need for one swing, out and back?* Its first shaking step is 213.27 cm⁻¹, from the constants in the tables [@huberherzberg2026]. The time of the swing is
$$ t = \frac{1}{c\tilde\nu} = \frac{1}{2.998\times10^{10}\;\mathrm{cm\,s^{-1}} \times \qty{213.27}{cm^{-1}}} = \qty{156}{fs}. $$

*Look back.* While the bond goes out and back once, 87 waves of the green light pass by (@fig:fcp-two-clocks). For the light the nuclei hardly move.
:::

::: figure fig:fcp-two-clocks {fig=p5-08-two-clocks width=1}
One swing of the bond of iodine and the green light, on one scale of time. The strip below shows the first tenth of the swing, ten times larger. Computed.
:::

How far do the nuclei get while one wave passes? In the lowest state the bond of iodine shakes by about 5 pm to each side. At the fastest point it changes by 0.2 pm in a femtosecond. In 1.80 fs this makes less than 0.4 pm. The bond is 267 pm long. The change is one part in seven hundred.

Iodine is heavy and its bond is soft, so it is a slow molecule. But the same is true for faster ones. $\ce{N2}$ needs 14 fs for a swing. Even $\ce{H2}$, the fastest of all, needs 8 fs, while the ultraviolet light that lifts its electrons needs less than half a femtosecond.

## What the electron leaves behind {#sec:fcp-left-behind}

Q1 separated the two kinds of motion. The electrons are light and quick. For each distance $R$ of the nuclei they settle at once into a state, and its energy, plotted against $R$, is a curve (@def:ion-born-oppenheimer). For the lowest state of the electrons the curve is a valley. Its lowest point is the length of the bond.

Another state of the electrons has another curve. In iodine the light moves an electron from an orbital that weakens the bond a little to one that weakens it a lot. So the upper state still holds the molecule together, but less, and its valley is not so far down and lies further out. The tables have the numbers [@huberherzberg2026]. The bond is 266.6 pm long in the lower state and 302.5 pm in the upper one. That is 36 pm more.

And now the electron jumps. The new valley calls the nuclei to 302.5 pm. But they still stand near 266.6 pm, and they stand still, or nearly so. Can the light take them along? A photon has momentum, but not much. All the push of a green photon would give an iodine molecule a speed of 3 mm/s. In the warm vapour it flies at more than a hundred metres a second.

::: model mod:fcp-straight-up (Straight up) {lean="none: a picture of a motion, made precise by the overlap law of the next section"}
In the jump of an electron the nuclei keep their places and their speeds. In a drawing with the energy upwards and the distance of the nuclei to the right, the arrow goes straight up.

This is the picture behind the **Franck-Condon principle**. James Franck gave the idea in 1926, and Edward Condon made a rule for the strength of the bands from it in the same year [@franck1926; @condon1926].
:::

::: figure fig:fcp-straight-up {fig=p5-08-arrow-straight-up width=1}
One jump in three views. Left: the measured absorption of iodine vapour. Middle: the molecule before the jump and right after it, with the nuclei in the same places. Right: the two valleys and the arrow. The curves are drawn from the constants of the tables.
:::

## Where the arrow lands {#sec:fcp-lands}

Follow the arrow in @fig:fcp-lands. It begins in the lowest state, above the lowest point of the lower valley. It ends at the same distance, and there the upper curve is far above its floor. The arrow lands on the inner wall.

::: figure fig:fcp-lands {fig=p5-08-where-the-arrow-lands width=1}
The upper valley of iodine with some of its shaking levels. The arrow comes from below at 267 pm and lands about 3,300 cm⁻¹ above the floor, near the level with the number 30. The curve is computed from the measured levels.
:::

We can say how high it lands. The upper curve can be computed from the levels of the shaking and the turning that were measured. At 267 pm it is about 3,300 cm⁻¹ above its floor. The step there is small, and a molecule with this energy is near the level $v' = 30$. (One stroke marks the upper state and two strokes the lower one. So $v'$ counts the shaking steps up there, and $v''$ those down here.)

So the light gave the molecule two things in one jump. It lifted an electron, and it left the bond *pressed together*, like a spring that somebody holds with two fingers. Then the fingers are gone. The nuclei fly apart, turn round far outside, and come back. The molecule shakes with thirty steps, although the light never touched its nuclei.

*In one line:* the light moves the electron, and afterwards the new valley moves the nuclei.

Compare this with Chapter 4. There infrared light gripped the swing of a charge and gave *one* shaking step, and two only seldom. Here thirty steps come at once, and the rule of the one step does not hold. It was made for a jump inside one valley. This is a jump to another one.

## How long is a jump? {#sec:fcp-how-long}

A careful reader has an objection. The lamp shines for hours. Nobody knows when the photon comes, or if the jump took one wave or a thousand of them. How can we compare it with a swing?

The objection is right, and the two clocks are a picture and not a proof. What they show is this: nothing in the jump *asks* the nuclei to move. The force of the light acts on the electrons, and the nuclei are too heavy to follow it. The next section says the same without a clock. There the nuclei have a cloud of places before the jump, and the jump does not change it. Then we need no story about the time.

::: check chk:fcp-draw-the-arrow
@fig:fcp-check-arrow shows two valleys and three arrows.

1. Which arrow is right for a molecule that begins in its lowest state?
2. What would the nuclei have to do during the jump for each of the two others?
3. The upper valley stands exactly above the lower one. Where does the arrow land now?
:::

::: figure fig:fcp-check-arrow {fig=p5-08-check-draw-the-arrow width=0.9}
For the question. The two valleys are invented.
:::
