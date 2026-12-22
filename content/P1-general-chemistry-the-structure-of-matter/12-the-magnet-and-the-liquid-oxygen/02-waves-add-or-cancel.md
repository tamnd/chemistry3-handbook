---
title: Waves add or cancel
---

Take the smallest molecule that can exist: two protons and *one* electron. It is the ion $\ce{H2+}$, and it is left over when a hydrogen molecule in a discharge lamp loses one of its electrons. The dots cannot draw it. So forget the pairs for some pages, and ask what one electron does when it has two nuclei.

When it is near the left proton, it hardly notices the right one. Then its cloud must look like the 1s cloud of a hydrogen atom. Near the right proton the same holds. So the orbital that we look for is made of two 1s clouds, somehow put together. How do you put two clouds together?

## A cloud has a wave behind it

You do not add the clouds. A cloud says how often the electron is found at a place, and Chapter 6 gets it from a wave: you square the height of the wave at that place. The height can be above zero or below. Look at @fig:mag-two-waves. A 1s wave and the same wave turned upside down are two different waves, but their squares are equal. No measurement on a single hydrogen atom can tell them apart.

::: figure fig:mag-two-waves {fig=p1-12-two-waves width=1}
A 1s wave of hydrogen along a line through the nucleus, with the plus sign and with the minus sign. The square of the height gives the cloud, and it is the same for both.
:::

With one atom the sign is a matter of taste. With two atoms it is not. Two waves in the same place add up, height by height, as the light from two slits does in Chapter 5. If both have the same sign, they add. If one is turned over, they cancel. These are the only two ways for two equal atoms, and the electron can have either of them. @fig:mag-waves-add-or-cancel shows both, for protons that come nearer.

::: figure fig:mag-waves-add-or-cancel {fig=p1-12-waves-add-or-cancel width=1 interactive=waves-add-or-cancel}
Two protons and one electron at three distances. The dashed lines are the two 1s waves, the solid line is their sum (above) or their difference (below), and the coloured area is the cloud. Each solid wave has been scaled so that its cloud holds one electron.
:::

Follow the upper row of @fig:mag-waves-add-or-cancel from left to right. As the protons come together, the place between them fills. In the lower row it stays empty at each distance, because in the middle the two waves always have the same height with opposite signs.

## Two clouds for one electron

An orbital that belongs to a whole molecule and not to one atom is called a **molecular orbital**. We have found two of them. @fig:mag-clouds-of-h2 shows both as clouds of dots, and they have names.

The sum is written $\sigma$ (sigma). It is a *bonding* orbital. In 53 of 100 measurements the electron is between the two protons, that is, between two planes through them. For a cloud that is half a left atom and half a right atom, it would be 47. The difference is written $\sigma^*$ (say "sigma star"), and it is the **antibonding orbital**. Here the electron is between the protons in only 26 of 100 cases. On the plane halfway between them it is never found. Such a surface is a node, and it parts the plus side of the wave from the minus side.

::: figure fig:mag-clouds-of-h2 {fig=p1-12-clouds-of-h2 width=0.95}
The electron of $\ce{H2+}$ in the sum (left) and in the difference (right), at 106 pm. Simulated: each dot is one place, drawn by chance from the square of the wave. The colour gives the sign. The black points are the protons.
:::

::: example ex:mag-in-the-middle (How much cloud is in the middle?)
Halfway between the protons both waves have the same height. Call it $a$. The sum has the height $2a$, and its square is $4a^2$, four times the cloud of one atom at this place.

That is too much electron, because the sum has grown in other places as well. It has to be scaled down until the whole cloud holds one electron. For two 1s waves at 106 pm the scale takes $4a^2$ down to $1.26\,a^2$. Two half clouds without any waves would give $\frac12 a^2 + \frac12 a^2 = a^2$.

So the waves bring 26 percent more electron into the middle. For the difference the number is $(a - a)^2 = 0$, and no scale can change that.
:::

What does each orbital cost? An electron between two protons is pulled by both, and it holds them together like a hand that holds two others. In the antibonding orbital it is found more often behind the protons, and there it pulls them apart. This is a good first reason, but not all of it. The electron of the sum also has more room than in a single atom, and Chapter 6 says that more room means less energy of motion. Both together decide.

You can calculate the energy with the two sums and with nothing else. The result is @fig:mag-split-against-distance. Read it as you read the valley of Chapter 9.

::: figure fig:mag-split-against-distance {fig=p1-12-split-against-distance width=0.95}
The energy of two protons and one electron against the distance $d$. Zero is a hydrogen atom and a proton far apart. The curves come from the sum and the difference of two 1s waves and from nothing else. The open circle is the measured ion.
:::

The sum has a valley. Its floor is at 132 pm, 1.76 eV below zero. The difference has none, and at each distance the protons would rather part. Compare this with the measured ion: 105.2 pm, and 2.65 eV to break it [@linstrom2026]. Our calculation finds the bond and gets two thirds of its strength. It is too simple by one point. Near two protons a 1s wave gets a bit narrower, and we did not let it. The two orbitals and their order stay the same in every better calculation.

## Two levels from one

The figure has the numbers for one molecule. The next argument needs no numbers, and it holds for any two equal atoms. All that you have to do is add two equations and subtract them.

::: derivation der:mag-two-levels (Two equal levels part)
Write an orbital as two numbers: $c_1$ says how much of the left wave is in it, and $c_2$ how much of the right one. Let $\alpha$ be the energy of an electron that stays with one atom. Let $\beta$ be the *coupling*, which says how strongly each atom acts on the wave at the other.

An orbital with a fixed energy $E$ keeps its shape. What the two atoms do to the number on each side must come out as $E$ times this number:
$$ \alpha c_1 + \beta c_2 = E c_1, \qquad \beta c_1 + \alpha c_2 = E c_2. $$

Add the two equations, and then subtract the second from the first:
$$ (\alpha + \beta)(c_1 + c_2) = E\,(c_1 + c_2), \qquad (\alpha - \beta)(c_1 - c_2) = E\,(c_1 - c_2). $$

If $c_1 + c_2$ is not zero, you may divide the first equation by it, and $E = \alpha + \beta$. Then the second one demands $c_1 = c_2$, which is the sum of the waves. If $c_1 + c_2 = 0$, the wave is the difference, $c_2 = -c_1$, and the second equation gives $E = \alpha - \beta$. There is no third way. (If $\beta = 0$, both have the energy $\alpha$, as for two atoms far apart.)
:::

::: lean der:mag-two-levels
**A computer checked this.** Lean took the two equations, a coupling $\beta$ that is not zero, and an orbital in which not both numbers are zero. It checked that there are exactly the two cases of the text. The two equations are a model of a molecule. That molecules follow them was not checked by a proof, but by measured energies.
:::

For two 1s waves $\beta$ is negative. So the sum, with $\alpha + \beta$, lies below the level of the atom, and the difference, with $\alpha - \beta$, lies above it. The nearer the atoms, the stronger the coupling, and the farther the two levels part.

You can also let a computer find the two levels without any trick. Give the left wave the weight 1 and the right one the weight $x$. The first of the two equations then says $E = \alpha + \beta x$, and the second says $E = (\beta + \alpha x)/x$. For most $x$ these are two different energies, so such a mix is no orbital. This function, in the language Go, searches for the $x$ where they agree:

```go file=examples/P1/two-waves/main.go region=level
// level looks for the mix 1 : x of two equal waves, with x from lo to hi,
// for which the two equations give one and the same energy.
func level(alpha, beta, lo, hi float64) (x, energy float64) {
    differ := func(x float64) float64 {
        return (alpha + beta*x) - (beta+alpha*x)/x
    }
    for range 60 { // halve the space each time
        x = (lo + hi) / 2
        if differ(lo)*differ(x) <= 0 {
            hi = x
        } else {
            lo = x
        }
    }
    return x, alpha + beta*x
}
```

The whole program is in the folder `examples/P1/two-waves` of the repository of this book. With $\alpha = -13.6$ eV and $\beta = -2$ eV it finds $x = 1$ with $-15.6$ eV and $x = -1$ with $-11.6$ eV, which are $\alpha + \beta$ and $\alpha - \beta$. Then it draws both waves along the line through the two atoms. (The 2 eV is a round number for a try, not a measured one.)

Remember it as a sentence: *two waves go in, two orbitals come out, one lower and one higher.* The upper one is not a mistake in the drawing, and you cannot leave it out. You will see in a moment that it can hold electrons, and what happens then.

## Fill them

Now the electrons go in, and the rules are those of Chapter 7. The lowest orbital comes first, and each orbital holds two electrons with opposite spins. @fig:mag-h2-diagram does this for $\ce{H2}$.

::: figure fig:mag-h2-diagram {fig=p1-12-h2-diagram width=0.95}
The level diagram of $\ce{H2}$. Outside stand the 1s levels of the two atoms, in the middle the two orbitals of the molecule. The two lower energies are measured: they are what it takes to free an electron from the atom and from the molecule. The height of $\sigma^*$ is only a sketch.
:::

The two numbers in the figure are photoelectron energies, as in Chapter 7. It takes 13.60 eV to free the electron of a hydrogen atom, and 15.43 eV to free one from the molecule [@linstrom2026]. The electron does lie deeper in the molecule. (Do not double the difference and expect the bond energy. The two electrons also push each other, and that part does not show up in a simple sum.)

And here is the pair of the Lewis structure. We did not put it in. One orbital lies lowest, it has room for two electrons, and so two electrons sit in it. The pair comes out.

An electron in a bonding orbital holds the molecule together, and an electron in an antibonding one does the opposite. So count both.

::: definition def:mag-bond-order (Bond order) {lean="none: a rule for counting electrons"}
The **bond order** of a molecule of two atoms is half the difference between the number of electrons in bonding orbitals, $N_\mathrm{b}$, and the number in antibonding orbitals, $N_\mathrm{a}$:
$$ \text{bond order} = \frac{N_\mathrm{b} - N_\mathrm{a}}{2}. $$
:::

The half is there because of history. Chemists counted pairs before they counted electrons, and with it one pair gives the order one.

## One, two, three, four electrons

The same two levels serve for four particles. Put in one electron, then two, three and four, as in @fig:mag-four-small-diagrams.

::: figure fig:mag-four-small-diagrams {fig=p1-12-four-small-diagrams width=1}
The same two levels with one, two, three and four electrons.
:::

The energies are not the same for helium as for hydrogen, but the pattern is. What does the measurement say?

| | $\ce{H2+}$ | $\ce{H2}$ | $\ce{He2+}$ | $\ce{He2}$ |
|---|---|---|---|---|
| electrons in $\sigma$ and $\sigma^*$ | 1 and 0 | 2 and 0 | 2 and 1 | 2 and 2 |
| bond order | ½ | 1 | ½ | 0 |
| energy to part the atoms, in eV | 2.65 | 4.48 | almost 2.5 | 0.00000015 |

The first two energies come from the spectra of hydrogen [@linstrom2026], the third is the depth of the valley of $\ce{He2+}$ [@jansen2017], and the last was measured in a beam of cold helium [@zeller2016]. Look at the columns with the order ½. One electron holds two protons with 2.65 eV. In $\ce{He2+}$ there are three electrons, and the bond is no stronger, because the third one undoes the work of one of the others.

Now you can check your prediction. Two helium atoms have four electrons. Two go down, two must go up, and the order is zero.

::: derivation der:mag-no-helium-molecule (Why four electrons gain nothing)
Two electrons with $\alpha + \beta$ and two with $\alpha - \beta$ have together
$$ 2(\alpha + \beta) + 2(\alpha - \beta) = 4\alpha. $$
That is the energy of the four electrons in two separate atoms. The coupling has dropped out.

In truth it is a little worse. The sum of two waves had to be scaled down, because the waves lie on each other in the middle. The difference has to be scaled up. If $S$ is the overlap of the waves, a number between 0 and 1, and if we count the energy from $\alpha$, the two levels are $\beta/(1+S)$ and $-\beta/(1-S)$. The way up is longer than the way down, and the four electrons have
$$ \frac{2\beta}{1+S} - \frac{2\beta}{1-S} = \frac{-4\beta S}{1-S^2}, $$
which is above zero, because $\beta$ is negative. Two helium atoms that come near push each other away.
:::

::: lean der:mag-no-helium-molecule
**A computer checked this.** Lean checked both sums. It also checked that the second one is above zero for each negative $\beta$ and each overlap between 0 and 1. It took the two levels with the overlap as they stand here, because the text does not derive them.
:::

This is the reason behind the name "noble gas", for helium at least. The tiny 0.00000015 eV that is left in the table has another source, a weak pull between all atoms, which has a chapter of its own later in this volume. In a balloon at room temperature the average knock carries more than a hundred thousand times as much. A pair of helium atoms would not outlive the first one.

## The upper orbital is real

You may still think of $\sigma^*$ as an empty seat that exists only on paper. A flash of light shows that it is more than that.

Let a photon hit the ion $\ce{H2+}$. If it carries the right energy, it lifts the electron from $\sigma$ to $\sigma^*$, as a photon lifts the electron of an atom in Chapter 5. Now the bond order is $-\frac12$. The protons are still 106 pm apart, but they sit high on the upper curve of @fig:mag-split-against-distance, and there is no valley. They slide down to the right, and the ion falls into an atom and a proton. @fig:mag-antibonding-is-real shows the three moments. This break-up has been measured and calculated many times [@haxton2013].

::: figure fig:mag-antibonding-is-real {fig=p1-12-antibonding-is-real width=1}
What one photon does to $\ce{H2+}$. The light does not push the protons apart. It moves the electron into the other orbital, and then nothing holds them any more.
:::

Light that breaks a bond without any heat is common, and often an electron that has moved to an antibonding orbital is the reason. So an orbital can matter even when it is empty. It is a place that an electron can go to, and it has its price before anybody sits there.

::: check chk:waves-add-or-cancel
1. Someone shoots one electron out of $\ce{H2}$. Does the bond get longer or shorter? What does the bond order say?
2. A molecule has 6 electrons in bonding and 4 in antibonding orbitals. What is its bond order?
3. In the middle between the protons, the sum has 1.26 times the cloud of two half clouds. For a larger distance, will this number grow or shrink? The number is $2/(1+S)$, and the overlap $S$ goes to zero when the atoms part.
4. A friend says: "An antibonding orbital is a place where no electron can be." Correct the sentence.
5. Which of the four particles in the table does a magnet pull on?
:::
