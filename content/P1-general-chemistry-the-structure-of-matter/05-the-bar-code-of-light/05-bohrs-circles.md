---
title: Bohr's circles
---

We have the ladder of hydrogen, measured to five digits. Nothing in it says *why*. Why does an electron have these energies and no others? Where does the number 13.598 eV come from? In 1913 Niels Bohr tried to draw an atom that has this ladder. The usual sign for an atom, a dot with rings around it, grew out of his drawing. The drawing is wrong, and you should know exactly how wrong.

## A picture with a hole in it {#sec:lin-a-picture-with-a-hole}

Chapter 4 left us with a heavy nucleus and light electrons around it. Unlike charges attract. So the first idea is a small sun with planets: the electron runs round the nucleus, and the attraction holds it on its circle.

This picture has a hole. A charge that runs in a circle ought to send out light all the time, as the charges in the aerial of a radio station send out waves. The light takes energy away. So the circle must shrink, and in the end the electron falls into the nucleus [@bohr1922, p. 12]. On the way down it would give all colours, and no lines (@fig:lin-falling-electron). By this reasoning no atom could exist, and yet you are made of them.

::: figure fig:lin-falling-electron {fig=p1-05-falling-electron width=1}
A small sun with one planet, and its light. The path on the left is drawn with few turns, so that you can see them. The strip at the top right is what this path would give, and the strip below is what a lamp gives.
:::

Bohr did not mend the hole. He put up a sign: here it is forbidden.

::: model mod:lin-bohr (Bohr's atom with one electron) {lean="none: a model with assumptions, not a statement to prove"}
1. The electron runs on a circle around the nucleus, held by the attraction of the charges.
2. Only certain circles are allowed. In hydrogen their radii are $n^2 a_0$, with $n = 1, 2, 3, \ldots$ and $a_0 = \qty{52.9}{pm}$.
3. On an allowed circle the electron gives no light. A photon comes out only when it jumps from one circle to a smaller one.

Two opposite charges $e$ at the distance $r$ have the energy $-(\qty{1.440}{eV.nm})/r$. The motion on a circle gives half of this back. So on the circle $n$
$$ E_n = -\frac{\qty{1.440}{eV.nm}}{2\,n^2 a_0} = -\frac{\qty{1.440}{eV.nm}}{2 \times \qty{0.0529}{nm}} \cdot \frac{1}{n^2} = -\frac{\qty{13.6}{eV}}{n^2}. $$ {#eq:lin-bohr}
:::

There is the ladder, with the right number in front. @fig:lin-bohr-model draws the circles and says what they are worth.

::: figure fig:lin-bohr-model {fig=p1-05-bohr-model width=1}
Bohr's first three circles, true to scale. No atom looks like the drawing on the left.
:::

You may object that $a_0$ was chosen to make it fit. It was not. Bohr computed it from the charge of the electron, its mass and the constant of Planck. All three had been measured on other things, on oil drops, on rays in a tube and on hot bodies, and never on the lines of hydrogen. With the digits of today the three numbers give 13.606 eV. The nucleus is not infinitely heavy and moves a little too, and with this correction the result is 13.598 eV. The measured value is 13.5984 eV [@sansonetti2005].

This was a great success, and it came with a second gift. The smallest circle has a diameter of 0.106 nm. That is about the size of an atom, and nobody had put the size in.

## One electron and two protons {#sec:lin-one-electron-two-protons}

A model must say something new. Bohr's says what happens when the nucleus has a larger charge. Take helium, with $Z = 2$ protons, and remove one of its two electrons. The ion $\ce{He+}$ is left, and it has one electron as hydrogen has.

The nucleus now pulls twice as strongly. The circle becomes half as large. Twice the charge at half the distance gives *four* times the energy. For the nuclear charge number $Z$ the factor is $Z^2$:
$$ E_n = -\qty{13.6}{eV} \times \frac{Z^2}{n^2} \qquad \text{for one electron.} $$ {#eq:lin-one-electron}

@fig:lin-hydrogen-and-ion has the two ladders. To free the electron of $\ce{He+}$ should cost $4 \times 13.6 = 54.4$ eV. The tables of NIST say 54.418 eV [@sansonetti2005]. Is this a test of the model? No, because this number was not measured. NIST computes it from the full theory of one electron, which also counts small effects that Bohr left out, and its database marks such values [@kramida2024]. The test is a line that somebody saw. The example has one.

::: figure fig:lin-hydrogen-and-ion {fig=p1-05-hydrogen-and-ion width=0.85}
The ladders of $\ce{H}$ and $\ce{He+}$ on one scale. The second step of the ion lies as high as the first step of hydrogen. Which step of the ion lies as high as the second step of hydrogen?
:::

::: example ex:lin-helium-ion (A blue line of the helium ion)
The electron of $\ce{He+}$ jumps from the level 4 to the level 3. The energy is
$$ \qty{54.418}{eV} \times \left(\frac{1}{9} - \frac{1}{16}\right) = \qty{2.6453}{eV}, $$
and the wavelength is 1239.84/2.6453 = 468.7 nm in empty space, or 468.6 nm in air. This is blue. In hydrogen the same jump, from 4 to 3, lies in the infrared at 1876 nm, four times as long. The table gives a strong line of $\ce{He+}$ at 468.57 nm in air.
:::

Such lines had made trouble before. Some stars show a row of lines that looks so much like Balmer's that Rydberg gave them to hydrogen. But nobody could make them in pure hydrogen. They came when a strong current went through hydrogen mixed with helium. With $Z = 2$ in Bohr's formula the owner had a name: it was the ion of helium [@bohr1922, p. 20].

@fig:lin-two-rows has the two rows. Every second line of the ion stands almost on a line of hydrogen, and between two of them the ion has one line more. Why is that so, and why only *almost*? You can find both reasons yourself in @exr:lin-ion-beside-hydrogen.

::: figure fig:lin-two-rows {fig=p1-05-two-rows width=1}
One row of lines of $\ce{He+}$, computed, over the four lines of hydrogen. A dashed line joins two lines that lie less than 0.3 nm apart.
:::

## Two electrons are too many {#sec:lin-two-electrons-are-too-many}

Now put the second electron back. The helium atom has two electrons, and they repel each other. You can still draw a circle with one electron on each side of the nucleus. If you work out the energy, freeing one electron should cost 28.9 eV. The measured value is 24.59 eV [@sansonetti2005]. @fig:lin-bohr-fails-helium has the three cases side by side.

::: figure fig:lin-bohr-fails-helium {fig=p1-05-bohr-fails-helium width=0.85}
Right twice, and then wrong by 18 percent. The one thing that changed is the number of electrons.
:::

For hydrogen the model is right to a part in ten thousand. For the next atom in the table it misses by 18 percent, and no better choice of the circles repaired it. And since most of chemistry is about atoms with many electrons, chemistry cannot stand on these circles.

The trouble goes deeper than a wrong number. An electron in an atom has no path. The question where it is at this moment and where it will be next has no answer, and Chapter 6 has the experiment that shows it. So the word "orbit" goes out with the circles.

What remains? Go back to what was measured. The *levels* remain, because they follow from the lines and not from the circles. The jump from one level to another remains, and so does the photon that carries away the difference. They were there in @sec:from-lines-to-levels, before we drew any circle.

How can a wrong picture give the right numbers? For one electron, the theory that replaced it has the same formula for the energies, and it has no circles in it. Bohr had a true part, the levels, inside a false one. Remember this when a model fits its data. A right number supports the picture behind it, and it does not make the picture true.

::: check chk:bohrs-circles
1. $\ce{Li^{2+}}$ has three protons and one electron. How much energy frees the electron?
2. Compute the wavelength of the jump from 2 to 1 in $\ce{He+}$. In which part of the spectrum is it?
3. How large is the radius of Bohr's fourth circle in hydrogen?
4. Which of these were measured, and which belong only to the picture: the 13.598 eV, the 212 pm of the second circle, the 121.57 nm of a Lyman line?
5. A friend computes the lines of the neutral helium atom with $Z = 2$ in @eq:lin-one-electron. What do you tell him?
:::
