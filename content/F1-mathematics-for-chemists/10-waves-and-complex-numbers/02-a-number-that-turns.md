---
title: A number that turns
---

A tone with the amplitude 1 mV shows 0.5 mV. Is it going up or down? @fig:wav-turning-arrow answers with a trick. Think of an arrow of the length 1 that turns around one of its ends, at a steady pace and against the clock. Light from above throws its shadow on the level axis. The tip of the shadow runs to and fro, and its position is $\cos\theta$, where $\theta$ is the angle of the arrow. This is our tone.

::: figure fig:wav-turning-arrow {fig=f1-10-turning-arrow width=1 interactive=arrow-and-shadows}
An arrow that turns, and its two shadows against the angle. The shadow on the level axis is the cosine, and the shadow on the upright axis is the sine. At 60° and at 300° the first shadow is the same, and the second one tells the two apart.
:::

One shadow leaves you with two possible arrows. The second shadow, on the upright axis, decides. So a full account of a tone at one moment needs two numbers, the two shadows, or the arrow itself.

The nuclei in the magnet turn in this way, and the instrument writes down both shadows. How can one coil give two? The instrument compares the voltage with two steady tones of its own that are a quarter of a swing apart, and each comparison gives one shadow [@wikipediaiq2026]. Each reading of the hum is a pair, and @sec:a-tone has shown you the first number of it. You know arrows as pairs of numbers from Chapter 8. But a turning arrow has a calculation of its own, which is much shorter than sines and cosines. It starts with a strange question.

## Half of a half turn {#sec:wav-quarter-turn}

What does it do to an arrow when you multiply it by $-1$? The arrow from 0 to 3 becomes the arrow from 0 to $-3$. It has made half a turn. Multiply by $-1$ again, and it makes the other half and is back.

Is there something that you can multiply by twice, to get one half turn? It would have to do a quarter turn each time. It would be a number whose square is $-1$. On the number line you will not find it, since each number there has a square that is zero or more. A quarter turn leaves the line, as you see in @fig:wav-quarter-turn. It points up.

So give the quarter turn a name, $\mathrm{i}$, and give numbers a whole plane to live in.

::: definition def:wav-complex (Numbers in a plane) {lean="none: a definition, with nothing to prove"}
A **complex number** is $z = x + \mathrm{i}\,y$ with two ordinary numbers $x$ and $y$. It is drawn as the arrow from 0 to the point $(x, y)$. The number $\mathrm{i}$ is the arrow $(0, 1)$, and
$$ \mathrm{i}\cdot\mathrm{i} = -1. $$ {#eq:wav-i}
:::

::: figure fig:wav-quarter-turn {fig=f1-10-quarter-turn width=0.8}
Start at 1 and make quarter turns against the clock. Two of them lead to $-1$, so $\mathrm{i}$ times $\mathrm{i}$ is $-1$. Four of them lead back to 1.
:::

The two shadows of the arrow have names too. The number $x$ is the *real part* and $y$ is the *imaginary part*. Both are ordinary numbers. The length of the arrow is $|z| = \sqrt{x^2 + y^2}$, as in Chapter 8, and its angle $\theta$ is counted from the level axis against the clock. @fig:wav-complex-plane shows $3 + 2\,\mathrm{i}$, with the length $\sqrt{13} = 3.61$ and the angle 33.7°.

::: figure fig:wav-complex-plane {fig=f1-10-complex-plane width=0.75}
The number $3 + 2\,\mathrm{i}$ as an arrow. You can say where its tip is, or how long it is and where it points. Both ways give the same arrow.
:::

You add two complex numbers as you add arrows: the first parts and the second parts, each for itself. You multiply them like any two brackets, and write $-1$ wherever $\mathrm{i}\cdot\mathrm{i}$ appears.

::: remark rem:wav-new (If this is new to you)
Draw the arrow $3 + 2\,\mathrm{i}$ on squared paper: three squares to the right and two up. Now multiply it by $\mathrm{i}$:
$$ \mathrm{i}\,(3 + 2\,\mathrm{i}) = 3\,\mathrm{i} + 2\,\mathrm{i}\cdot\mathrm{i} = -2 + 3\,\mathrm{i}. $$
Draw this arrow too: two squares to the *left* and three up. Turn the paper by a quarter, and the second arrow lies where the first one was. You have made a quarter turn by a multiplication. There is nothing more to the number $\mathrm{i}$ than this.
:::

## Turns add up {#sec:wav-turns-add}

If $\mathrm{i}$ turns by 90°, what do other complex numbers do? Take $z_1 = 2 + \mathrm{i}$. Then $z_1$ times another number $z_2$ is $2z_2 + \mathrm{i}z_2$: twice the arrow $z_2$, plus the arrow $z_2$ after a quarter turn. In @fig:wav-multiply-turns the two form a right-angled corner.

::: figure fig:wav-multiply-turns {fig=f1-10-multiply-turns width=1}
(a) The arrow $z_1 = 2 + \mathrm{i}$. (b) The product $z_1 z_2$ for $z_2 = 1 + \mathrm{i}$. It is built from $2z_2$ and from $\mathrm{i}z_2$, and the triangle has the shape of the one in (a). So the angles add, and the lengths multiply.
:::

::: derivation der:wav-product (What a product does) {lean="none: a property of complex numbers that the library Mathlib has"}
Let $z_1 = x_1 + \mathrm{i}\,y_1$. The product is
$$ z_1 z_2 = x_1\,z_2 + y_1\,(\mathrm{i}z_2). $$
The first part lies along $z_2$ and is $x_1$ times as long as $z_2$. The second part stands at a right angle to $z_2$, on the left side, and is $y_1$ times as long as $z_2$. The arrow $z_1$ is built in the same way, with $x_1$ along the level axis and $y_1$ at a right angle to it.

So the two right-angled triangles have the same shape. The triangle of the product is larger by the factor $|z_2|$, and it is turned by the angle of $z_2$. Its long side is $z_1 z_2$. This arrow has the length $|z_1|\,|z_2|$, and its angle is the angle of $z_1$ plus the angle of $z_2$.
:::

Lengths multiply, angles add. Test it with the numbers of the figure: $(2 + \mathrm{i})(1 + \mathrm{i}) = 2 + 2\,\mathrm{i} + \mathrm{i} - 1 = 1 + 3\,\mathrm{i}$. The angles of the factors are 26.6° and 45.0°, and the angle of $1 + 3\,\mathrm{i}$ is 71.6°. The lengths are $\sqrt5$ and $\sqrt2$, and the length of the product is $\sqrt{10}$.

An arrow of the length 1 with the angle $\theta$ has the shadows $\cos\theta$ and $\sin\theta$. So it is the number $\cos\theta + \mathrm{i}\sin\theta$, and to multiply by it is to turn by $\theta$ with no change of the length.

This pays back a debt of @sec:wav-beats. Turn first by $\theta_1$ and then by $\theta_2$. On one side this is one turn by $\theta_1 + \theta_2$, on the other side a product:
$$ \cos(\theta_1+\theta_2) + \mathrm{i}\sin(\theta_1+\theta_2) = (\cos\theta_1 + \mathrm{i}\sin\theta_1)(\cos\theta_2 + \mathrm{i}\sin\theta_2). $$ {#eq:wav-sum-rule}
Multiply out the right side. Its real part is $\cos\theta_1\cos\theta_2 - \sin\theta_1\sin\theta_2$, the rule that we used for the beats. The imaginary part gives the rule for the sine as a present. Nobody has to learn these two by heart.

## The slope of a turn {#sec:wav-euler}

Two turns, one after the other, are a product, and their angles add. Where have you seen that before? With powers: $\mathrm{e}^2\,\mathrm{e}^3 = \mathrm{e}^{2+3}$. Is a turn a power of something? The slope tells us. The function $\mathrm{e}^{k\theta}$ is the one that starts at 1 and whose slope is $k$ times itself, as @sec:the-rules has shown. What is the slope of a turning arrow? @fig:wav-slope-is-turned shows a small step.

::: figure fig:wav-slope-is-turned {fig=f1-10-slope-is-turned width=0.75}
An arrow of the length 1 turns by a small angle $\Delta\theta$. Its tip moves at a right angle to it, by a piece that is as long as the angle in radians.
:::

::: derivation der:wav-euler (A turn is a power of e) {lean="none: a property of complex numbers that the library Mathlib has"}
Call the arrow $z(\theta) = \cos\theta + \mathrm{i}\sin\theta$. Its tip runs on a circle with the radius 1. When the angle grows by $\Delta\theta$, the tip runs along an arc, and in radians the arc is as long as the angle. For a small step the arc is as good as straight, and it stands at a right angle to the arrow, on the left side (@fig:wav-slope-is-turned).

So the change $\Delta z$ is the arrow $z$ itself, turned by a quarter and made $\Delta\theta$ times as long: $\Delta z \approx \mathrm{i}z\,\Delta\theta$. Divide by $\Delta\theta$ and let the step get small:
$$ \frac{\mathrm{d}z}{\mathrm{d}\theta} = \mathrm{i}\,z, \qquad z(0) = 1. $$
This is the rule of the function $\mathrm{e}^{k\theta}$, with $k = \mathrm{i}$. Therefore we write
$$ \mathrm{e}^{\mathrm{i}\theta} = \cos\theta + \mathrm{i}\sin\theta. $$ {#eq:wav-euler}
:::

Say "e to the i theta", and see an arrow of the length 1 at the angle $\theta$. A real power, $\mathrm{e}^{k\theta}$, grows because its change points along itself. Here the change points sideways, so the arrow turns and never gets longer.

You may ask whether we are allowed to write an $\mathrm{i}$ in a power at all. Volume math3:N1, Chapter 15, has the way without pictures: a sum of powers that works for ordinary and for complex numbers alike, and gives the same arrow.

As a by-product you have the slopes of the two waves. The arrow $\mathrm{i}z$ is $-\sin\theta + \mathrm{i}\cos\theta$. So the slope of $\cos\theta$ is $-\sin\theta$, and the slope of $\sin\theta$ is $\cos\theta$. Take the slope twice, and $\cos\theta$ comes back with a minus sign. With $\theta = \omega_0 t$ each slope brings one factor $\omega_0$, so the slope of the slope of $\cos\omega_0 t$ is $-\omega_0^2\cos\omega_0 t$. This is the rule of the pendulum in @sec:eig-sum, whatever the size of the swing.

::: example ex:wav-arrow (Three arrows)
For $\theta = \pi/3$, which is 60°:
$$ \mathrm{e}^{\mathrm{i}\pi/3} = \cos 60^\circ + \mathrm{i}\sin 60^\circ = \qty{0.500}{} + \qty{0.866}{}\,\mathrm{i}. $$
For $\theta = \pi/2$ the arrow points up, and $\mathrm{e}^{\mathrm{i}\pi/2} = \mathrm{i}$. For $\theta = \pi$ it points to the left: $\mathrm{e}^{\mathrm{i}\pi} = -1$. Multiply the first arrow by itself twice, and you are at $3 \times 60^\circ = 180^\circ$, at $-1$ again. You can check it with 0.500 and 0.866.
:::

## A whole tone in one number {#sec:wav-tone-as-arrow}

Now let the angle grow with the time, $\theta = 2\pi\nu t + \varphi$, and give the arrow the length $s_0$. Then its first shadow is the tone of @eq:wav-tone, and the arrow is

$$ s(t) = s_0\,\mathrm{e}^{\mathrm{i}(2\pi\nu t + \varphi)} = \left(s_0\,\mathrm{e}^{\mathrm{i}\varphi}\right)\mathrm{e}^{\mathrm{i}2\pi\nu t}. $$ {#eq:wav-turning-tone}

The bracket on the right does not depend on the time. It is one complex number that holds the amplitude, as its length, and the phase, as its angle. It is the arrow at the moment when the clock starts. The factor behind it does the turning.

This makes it easy to add waves of the same frequency. All their arrows turn at the same pace, so the picture turns as a whole and keeps its shape. Add the arrows at the start, and you have the sum for all times.

::: example ex:wav-add (Two waves with a phase between them)
Two waves have the same frequency and the amplitudes 3 and 2. The second is ahead by 60°. What is their sum?

The arrows at the start are $3$ and $2\,\mathrm{e}^{\mathrm{i}\pi/3} = 1.000 + 1.732\,\mathrm{i}$. Their sum is $4.000 + 1.732\,\mathrm{i}$. It has the length
$$ \sqrt{\qty{4.000}{}^2 + \qty{1.732}{}^2} = \qty{4.36}{}, $$
and its angle has the tangent $1.732/4.000 = 0.433$, so it is 23.4°. The sum is a wave with the amplitude 4.36, and it is ahead of the first wave by 23.4°. @fig:wav-add-as-arrows shows the arrows and the waves.
:::

::: figure fig:wav-add-as-arrows {fig=f1-10-add-as-arrows width=1}
Two waves and their sum. (a) The three arrows at the start. (b) The three waves. The sum is as high as the long arrow in (a), and its crest lies between the other two.
:::

Look back at @fig:wav-add-and-cancel. In step, the arrows 3 and 2 point the same way, and the sum is 5. Against each other they point in opposite ways, and it is 1. For every other angle the sum lies between, and now you can compute it. An X-ray that comes out of a crystal is a sum of this kind, with one arrow from each atom.

## Which way does it turn? {#sec:wav-which-way}

An arrow can also turn *with* the clock. Then its angle gets smaller, and we give it a negative frequency. On the level axis nobody sees the difference, because $\cos(-\theta) = \cos\theta$. An ear cannot hear a sign either. In the second shadow the sign is there: $\sin(-\theta) = -\sin\theta$. @fig:wav-which-way shows both cases.

::: figure fig:wav-which-way {fig=f1-10-which-way width=1}
Two tones, of $+422$ Hz and of $-422$ Hz. The first shadow (solid) is the same for both. The second shadow (dashed) turns over.
:::

For our spectrometer this matters. The coil gives a tone near 400 MHz, and the instrument takes a fixed frequency $\nu_\mathrm{r}$ away. In the language of arrows this is one multiplication, by an arrow that turns the other way:

$$ \mathrm{e}^{\mathrm{i}2\pi\nu t}\;\mathrm{e}^{-\mathrm{i}2\pi\nu_\mathrm{r} t} = \mathrm{e}^{\mathrm{i}2\pi(\nu-\nu_\mathrm{r})t}. $$ {#eq:wav-carrier}

Imagine a child on a merry-go-round, and a friend who runs beside it at the same speed. The friend sees the child stand still. If the friend runs a bit faster, the child seems to go slowly backwards. The instrument runs along at $\nu_\mathrm{r}$ and sees what is left.

::: example ex:wav-ethanol-offsets (The two tones of ethanol)
The database gives the places of the two groups as 3.645 ppm and 1.175 ppm [@bmse000297]. The unit ppm is a millionth of the frequency of the spectrometer, here 400.13 MHz, so 1 ppm is 400.13 Hz. For this record the fixed frequency lay at 4.700 ppm. What is left?
$$ (\qty{3.645}{} - \qty{4.700}{}) \times \qty{400.13}{Hz} = \qty{-422}{Hz}, \qquad (\qty{1.175}{} - \qty{4.700}{}) \times \qty{400.13}{Hz} = \qty{-1410}{Hz}. $$
Both arrows turn with the clock. The nuclei are slower than the instrument that runs along with them.
:::

With one shadow only, nobody could tell a group at 3.645 ppm from one at 5.755 ppm, on the other side of the fixed frequency. With both shadows there is no doubt. So the imaginary part of a signal is a voltage like the real part, and it carries half of what you know.

::: check chk:a-number-that-turns
1. Multiply $1 - 2\,\mathrm{i}$ by $\mathrm{i}$, and draw both arrows. Then multiply by $\mathrm{i}$ once more. Where are you?
2. Which length and which angle has the product of $2\,\mathrm{e}^{\mathrm{i}\pi/4}$ and $3\,\mathrm{e}^{\mathrm{i}\pi/2}$? You need no cosine for this.
3. Two waves have the same frequency and the same amplitude $s_0$. The second is ahead by 120°. What is the amplitude of the sum? Try it with three arrows on paper first.
4. An instrument records only the first shadow of a tone and finds 300 Hz. Which two frequencies could the arrow have?
:::

Now a tone is an arrow, and a sum of tones is a sum of arrows that turn at different paces. From outside you see the tip of the last one dancing about. Can you find out from this dance which arrows are in it?
