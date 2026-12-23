---
title: From lines to levels
---

Take the packets of three lines of hydrogen, with wavelengths measured in empty space. Two of them are ultraviolet, and one is the red line.

| wavelength, nm | $n_1$ and $n_2$ | energy of one packet, eV |
|---|---|---|
| 121.57 | 1 and 2 | 10.199 |
| 656.46 | 2 and 3 | 1.889 |
| 102.57 | 1 and 3 | 12.088 |

Add the first two energies. The sum is 12.088 eV, the third.

Think of a stair with uneven steps. You come down from the third step to the first. You can take it in one jump, or stand on the second step for a moment and take two. The height that you lose is the same. The packets of hydrogen add up as if the electron came down a stair like that, and @fig:lin-uneven-stair has its steps.

::: figure fig:lin-uneven-stair {fig=p1-05-uneven-stair width=1}
One stair, taken in two ways. The heights are the three energies of the table, to scale. The height here is energy, and the atom has no stair in it.
:::

## A line is a difference {#sec:lin-a-line-is-a-difference}

Say it without the stair. The electron in an atom cannot have every energy. It can only have certain values, and each allowed value is an **energy level**. While the electron stays on one level, the atom gives no light. When it goes from a higher level to a lower one, the atom loses energy, and one [[photon]] carries this energy away:
$$ h\nu = E_\text{upper} - E_\text{lower}. $$ {#eq:lin-jump}

@fig:lin-three-views-lamp follows the red line from the tube to the symbols. Where does the energy come from? From the current. Its electrons hit the atoms of the gas and lift them to higher levels. Such an atom is an [excited atom]{.idx}, written $\ce{H}^*$. It does not stay up for long. It falls by itself, and the light comes out.

::: figure fig:lin-three-views-lamp {fig=p1-05-three-views-lamp width=1}
The red line of hydrogen in three views. In the middle, a step up means more energy. It does not mean that the electron is higher in the tube, and the dot does not show where it is.
:::

Now the dark places in the spectrum have a reason. A colour is missing when no two levels have the right distance.

The rule of the last section gives the levels as well. Look at its shape: two terms, and one is taken from the other.

::: derivation der:lin-ladder (The ladder of hydrogen)
Multiply the law in @eq:lin-rydberg by $hc$. On the left stands $hc/\lambda$, the energy of the packet:
$$ h\nu = \frac{hcR_\mathrm{H}}{n_1^2} - \frac{hcR_\mathrm{H}}{n_2^2}. $$
Compare this with @eq:lin-jump. The upper level has the larger number $n_2$, and it enters the difference with a plus. So we have to read the second term as $E_\text{upper} = -hcR_\mathrm{H}/n_2^2$, and the first as $E_\text{lower} = -hcR_\mathrm{H}/n_1^2$. The constant in front is
$$ hcR_\mathrm{H} = \qty{1239.84}{eV.nm} \times \qty{1.09678e-2}{1/nm} = \qty{13.598}{eV}. $$
Each whole number has one level:
$$ E_n = -\frac{\qty{13.598}{eV}}{n^2}, \qquad n = 1, 2, 3, \ldots $$ {#eq:lin-ladder}
:::

One thing in this step was a choice. You can add the same energy to all levels, and no line moves, because the lines know only differences (@fig:lin-shift-the-zero). We chose zero for the level with $n$ without end. You will soon see what that zero means.

::: lean der:lin-ladder
**A computer checked this.** Lean checked that no other ladder gives these lines, once the levels with large $n$ come as near to zero as you like. It also checked why the lines of one series crowd. The higher a jump starts, the more energy it gives. All jumps down to the level $n_1$ stay below $hcR_\mathrm{H}/n_1^2$, and they come as near to this limit as you like. @eq:lin-jump and @eq:lin-rydberg went in as they are, for all whole numbers. That hydrogen obeys them is not a part of the proof. Only the measured lines can show that.
:::

::: figure fig:lin-shift-the-zero {fig=p1-05-shift-the-zero width=0.85}
One ladder with two choices of the zero. All four numbers beside the levels are different. The arrows are the same, and only the arrows can be measured with a grating.
:::

The first six levels are $-13.598$, $-3.400$, $-1.511$, $-0.850$, $-0.544$ and $-0.378$ eV. The minus signs make it easy to go wrong. $-1.511$ is *more* than $-3.400$, as 2 degrees below zero is warmer than 3. @fig:lin-lines-over-levels hangs the four lines that you can see over their jumps.

::: figure fig:lin-lines-over-levels {fig=p1-05-lines-over-levels width=1}
The strip has the colours, and the ladder has the energies. Every arrow stands under its line, and the number beside it is the energy in eV. The level $n = 1$ lies far below the edge of this picture, 10.2 eV under the level 2.
:::

The visible lines all end on the level 2. So this is Balmer's number two: it is the step on which these jumps land. The Lyman lines land on 1, and the Paschen lines on 3. @fig:lin-jumps-and-lines puts jumps from all three series side by side.

::: figure fig:lin-jumps-and-lines {fig=p1-05-jumps-and-lines width=1 interactive=jumps-and-lines}
Four levels, all the jumps between them, and the lines that they give, in nm. The axis is squeezed so that ultraviolet and infrared fit on it. The way from level 2 to level 1 is cut short. On the web page you choose the two levels.
:::

## How many levels for four lines? {#sec:lin-how-many-levels}

Take out the drawing that you made at the start of the chapter. Did you draw four levels, one for each line? Then it looks like drawing A of @fig:lin-lines-are-not-levels. The question is harder than it looks. In a study, more than a thousand students at universities were asked for the levels behind a spectrum of lines, and it gave them serious difficulties [@ivanjek2015].

::: figure fig:lin-lines-are-not-levels {fig=p1-05-lines-are-not-levels width=1}
Two answers to the same question. In drawing A, where does an arrow end? It ends on the paper, and not on a level.
:::

In drawing A an electron stands on a level and falls to nothing. But a fall needs two ends, and the light has the difference between them. Drawing B is right. The four lines need five levels, from 2 to 6.

And it goes the other way too. With four levels you can choose a pair in six ways: 4 and 3, 4 and 2, 4 and 1, 3 and 2, 3 and 1, 2 and 1. So four levels can give six lines, as @fig:lin-jumps-and-lines shows. Each of $N$ levels has $N - 1$ partners, and each pair is counted from both sides, so $N$ levels give at most $N(N-1)/2$ lines. A few levels make many lines. This is why the list of the lines of an element is so long and the list of its levels is short.

::: pitfall pit:lin-a-line-is-not-a-level (A line is not a level)
"The red line of hydrogen is the energy level at 1.889 eV." No level of hydrogen has this energy. The two levels lie at $-1.511$ and $-3.400$ eV, and 1.889 eV is the way between them. When you see the wavelength of a line, ask at once: from where, and to where?
:::

## The top of the ladder {#sec:lin-top-of-the-ladder}

On a true scale the ladder looks strange. @fig:lin-ladder-to-zero has it. The first step is by far the largest, and near the top the steps are so close that the pen cannot draw them apart.

::: figure fig:lin-ladder-to-zero {fig=p1-05-ladder-to-zero width=0.85}
The levels of hydrogen on one true scale. Below zero the electron belongs to the atom, and only the levels are allowed. Above zero it is free, and it can have any energy.
:::

Zero is the energy of an electron that has left the nucleus and is at rest, far away. An electron in the atom has less, and so its energy is negative. The number tells what it would cost to get the electron out. From the level 1 it costs 13.598 eV, and this is the [[ionization-energy>]] of hydrogen. A measurement gives 13.5984 eV [@sansonetti2005]. For a mole of atoms it is $13.598 \times 96.485 = 1312$ kJ. The crowd at the end of the Balmer series is now easy to read: these are the jumps from the top steps, where the electron is all but free, down to the level 2.

Does the ladder end at $n = 6$? No. But an atom in a high level loses its electron at a light touch, so in a lamp with much gas you do not find the highest lines.

## The same line, dark {#sec:lin-the-same-line-dark}

An electron can also go up, if the atom gets exactly the right energy. A photon can bring it. Then the photon is gone, and its colour is missing behind the gas. @fig:lin-up-and-down shows both ways. A spectrum with dark lines in it is an [absorption spectrum]{.idx}.

::: figure fig:lin-up-and-down {fig=p1-05-up-and-down width=1}
One pair of levels, two spectra. The bright line and the dark line have the same wavelength, because the way up is as long as the way down.
:::

The atom does fall down again after that, and gives light of the same colour. Why does it not fill the dark line? The light came from one side, and it leaves in all directions. Little of it goes on toward your eye.

An absorption spectrum has fewer lines than the lamp. A photon can only lift an electron from a level where one stands. In cold hydrogen all atoms are on the level 1, the [ground state]{.idx}, so the gas takes up the Lyman lines and lets the red line pass. The red line becomes dark only where some atoms are on the level 2 already. That needs a high temperature, and white stars have it.

A photon with the wrong energy passes through the gas. There is one exception, and @fig:lin-ladder-to-zero has it in the shaded field. With more than 13.598 eV every photon can free the electron from the level 1, because above zero all energies are allowed. What is left over becomes the motion of the electron.

## Which end is up? {#sec:lin-which-end-is-up}

For hydrogen we had a formula. Can you find the levels without one, when you have only the list of lines? Try it with the three energies at the start of this section. Put the first level at 0. Put the next one so far away from it that one line fits between them, and go on until each line is the difference of two levels. If you get stuck, go back and try the other side. A computer is patient at such work, and these lines in Go do it:

```go file=examples/P1/levels-from-lines/main.go region=ladder
// ladder adds at most more levels, until each line is a difference.
func ladder(levels, lines []float64, more int) []float64 {
    open := unexplained(levels, lines)
    if len(open) == 0 {
        return levels
    }
    if more == 0 {
        return nil
    }
    for _, line := range open {
        for _, e := range levels {
            for _, next := range []float64{e + line, e - line} {
                try := append(slices.Clone(levels), next)
                if found := ladder(try, lines, more-1); found != nil {
                    return found
                }
            }
        }
    }
    return nil
}
```

`levels` has the levels that are found so far. The short function `unexplained` gives the lines that are no difference of two of them. The whole program is in the folder `examples/P1/levels-from-lines` of the repository of this book.

For the three lines there are two answers. One ladder has its levels at 0, 1.89 and 12.09 eV, and the other at 0, 10.20 and 12.09 eV. The second one is hydrogen. The first one is the same ladder upside down, and it gives the same lines, because it has the same differences. So the lines of a lamp cannot tell you which end is up. Dark lines can. Cold hydrogen takes up 10.20 and 12.09 eV and lets 1.89 eV pass. Its atoms stand on the level where the two large steps begin, and that is the lowest one.

::: check chk:from-lines-to-levels
1. A photon takes hydrogen from level 1 to level 4. What energy must it have? How many different lines can such atoms give on the way down?
2. An atom of an invented element has levels at $-9.0$, $-5.0$ and $-3.0$ eV. Which energies do its photons have?
3. Somebody shifts all three levels of that element up by 2 eV. What happens to the lines?
4. A photon of 11.0 eV meets a cold hydrogen atom. What happens? What happens with 15.0 eV?
5. Sort these from low to high energy: $n = 5$, $n = 1$, a free electron at rest, $n = 2$.
:::
