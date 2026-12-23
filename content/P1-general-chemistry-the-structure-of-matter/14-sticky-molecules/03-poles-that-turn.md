---
title: Poles that turn
---

Nitrogen and carbon monoxide are nearly twins. Both molecules have two atoms, 14 electrons and the mass 28 u. One thing sets them apart. $\ce{N2}$ has two equal ends, and $\ce{CO}$ has a dipole moment, a small one of 0.112 D [@nelson1967]. Carbon monoxide is a poisonous gas, so this comparison comes from laboratories. When the two gases are cooled, carbon monoxide becomes a liquid at 81.7 K and nitrogen at 77.3 K. The dipole is worth four degrees.

That is not much. But 0.112 D is not much either. Is there more to gain with a larger dipole? @fig:sti-polar-or-not-pairs has seven pairs of molecules. In each pair the masses are nearly the same, and one of the two has the larger dipole moment.

::: figure fig:sti-polar-or-not-pairs {fig=p1-14-polar-or-not-pairs width=1}
Seven pairs of nearly equal mass. Hollow points: molecules with no dipole moment, or with less than 0.1 D. Full points: their polar partners, with the dipole moment in debye [@nelson1967]. Boiling points from [@rossini1952; @rossini1947], acetone from [@webbook2026].
:::

The polar partner boils higher in all seven. So a dipole helps. But look at the size of the gain, and compare it with the numbers in debye. Arsane, $\ce{AsH3}$, has only 0.20 D and gains 26 degrees. Dimethyl ether has 1.30 D and gains 17. The gain does not follow the dipole. Something else must be at work in the pairs, and you know it already: the clouds are different too.

To take the two effects apart, compute the pull of two dipoles.

## Four charges

Put two polar molecules in one line, so that the plus of the first faces the minus of the second. For the sum, each molecule is only a pair of charges, as in @def:sha-dipole. The energy of any two charges is in @eq:bon-coulomb. There are four pairs of charges with one charge from each molecule, so we add four terms. @fig:sti-four-charges lists them.

::: figure fig:sti-four-charges {fig=p1-14-four-charges width=1}
Two dipoles in one line, and the four pairs between them. The inner pair is the nearest one, and it pulls. The two pairs that push are a little farther apart, and the outer pair, which pulls again, is the farthest.
:::

:::: derivation der:sti-two-dipoles (Two dipoles in one line) {lean="none: a sum of four terms and one limit"}
Each molecule has the charges $-q$ and $+q$ at the distance $d$. The second molecule stands at the distance $r$ from the first. We write $k = 1/(4\pi\varepsilon_0)$.

1. *The places.* On the line, the charges of the first molecule are at 0 (minus) and $d$ (plus). Those of the second are at $r$ (minus) and $r + d$ (plus).
2. *Equal charges push.* Minus and minus are $r$ apart, and so are plus and plus. Together they give $+2kq^2/r$.
3. *Unlike charges pull.* The inner two are $r - d$ apart, the outer two $r + d$. They give
$$ -kq^2\left(\frac{1}{r-d} + \frac{1}{r+d}\right) = -kq^2\,\frac{2r}{r^2-d^2}. $$
4. *The sum.* Put both over one denominator:
$$ E = 2kq^2\left(\frac1r - \frac{r}{r^2-d^2}\right) = 2kq^2\,\frac{r^2 - d^2 - r^2}{r\,(r^2-d^2)} = -\frac{2kq^2d^2}{r\,(r^2-d^2)}. $$
5. *Far apart.* When $r$ is much larger than $d$, we can leave out $d^2$ beside $r^2$. With $\mu = qd$ this becomes
$$ E = -\frac{2k\mu^2}{r^3}. $$ {#eq:sti-two-dipoles}
6. *A test.* If the second molecule is turned round, all four terms change their sign, and so does $E$. Plus now faces plus, and the energy is positive. That is as it should be.
::::

See what is left. Four large terms nearly cancel, and the rest falls with the third power of the distance. Two ions at twice the distance still have half of the energy. Two dipoles have an eighth. The clouds of @sec:clouds-that-lean fall faster still, as @fig:sti-how-far shows.

::: figure fig:sti-how-far {fig=p1-14-how-far-a-pull-reaches width=1}
What is left of three energies when two particles move apart. They fall with the first, the third and the sixth power of the distance. Each curve is set to 100 percent at the start, so the picture compares how fast they fall and not how strong they are.
:::

So an ion is felt from far away. A dipole counts for the next neighbours, and a cloud that leans only where molecules nearly touch.

::: example ex:sti-dipoles (Water and hydrogen chloride)
From @ex:sha-hcl you know that 4.803 D is one whole charge over 100 pm. And in @sec:bon-what-pays two whole charges at 100 pm have 1389.4 kJ/mol. So measure $\mu$ in units of 4.803 D and $r$ in units of 100 pm.

Two molecules of water, 1.85 D each, at 300 pm in one line:
$$ E = -2 \times \qty{1389.4}{kJ/mol} \times \frac{(\qty{1.85}{}/\qty{4.803}{})^2}{3^3} = \qty{-15.3}{kJ/mol}. $$
Two molecules of hydrogen chloride, 1.08 D each, at 400 pm:
$$ E = -2 \times \qty{1389.4}{kJ/mol} \times \frac{(\qty{1.08}{}/\qty{4.803}{})^2}{4^3} = \qty{-2.2}{kJ/mol}. $$
At room temperature $RT$ is 2.48 kJ/mol. The dipoles of water hold on against the kicks, and those of hydrogen chloride hardly do.
:::

The pull between two molecules that comes from their dipoles is called the **dipole-dipole force**. Unlike the dispersion force it has a direction. In @fig:sti-two-dipoles-turn the left molecule stands still, and you turn the right one.

::: figure fig:sti-two-dipoles-turn {fig=p1-14-two-dipoles-turn width=1 interactive=two-dipoles-turn}
Two dipoles of 1.85 D at 300 pm. Each arrow points to the positive end, as in Chapter 11. The energy comes from the formula for small dipoles, @eq:sti-two-dipoles, times the cosine of the angle.
:::

In line they pull with 15.3 kJ/mol. Turn one by 90°, and nothing is left. Turn it all the way, and they push with the same 15.3. If the molecules of a liquid pointed in all directions by pure chance, pushes and pulls would cancel, and the dipoles would add nothing to the boiling point.

The formula for small dipoles is a shortcut. A computer can do without it and add up the four pairs of charges, plus and minus of the one with plus and minus of the other. In the language Go:

```go file=examples/P1/two-dipoles/main.go region=energy
// energy adds up the four pairs of charges of two dipoles, in kJ/mol.
// Each has the moment mu (D) and a plus and a minus the length d (pm)
// apart. The middles are at the distance r (pm). The first points along
// the line to the second, and the second is turned by an angle.
func energy(mu, d, r, angle float64) float64 {
    q := mu / debye / d // in whole charges
    sum := 0.0
    for _, a := range []float64{-1, 1} { // minus and plus of the first
        for _, b := range []float64{-1, 1} { // and of the second
            along := r + b*d/2*math.Cos(angle) - a*d/2
            across := b * d / 2 * math.Sin(angle)
            sum += whole * (a * q) * (b * q) / math.Hypot(along, across)
        }
    }
    return sum
}
```

The whole program is in the folder `examples/P1/two-dipoles` of the repository of this book. With charges that are only 1 pm apart it gives the $-15.3$ kJ/mol of the example, and nothing at 90°. The charges of a real molecule are not that close together. With the same dipole moment and 100 pm between plus and minus, the pull in line is 17.2 kJ/mol. So at 300 pm the shortcut is about a tenth too low, and it gets better with the distance.

## Heat shakes the order

They do not point by pure chance. A molecule that is turned to the good side has less energy, so it stays there a little longer. How much longer depends on the temperature. @fig:sti-heat-shakes-the-order shows the same molecules of hydrogen chloride in a cold box and in a warm one.

::: figure fig:sti-heat-shakes-the-order {fig=p1-14-heat-shakes-the-order width=1}
Left and middle: twenty molecules of $\ce{HCl}$, simulated with random numbers. Their places are held fixed, 400 pm apart, and only their directions change. Right: the mean energy of two such molecules that turn freely, against the temperature. The dashed line is the energy of the best order.
:::

In the cold, heads follow tails in rows. In the warm box you must search for an order. The curve on the right has the numbers. At 20 K the two molecules use 1.8 of the 2.2 kJ/mol that they could have. At 188 K, where hydrogen chloride boils, they use 0.5, and at room temperature 0.3. The hotter a liquid is, the less its dipoles are worth.

Compare this with the 16.2 kJ/mol that it takes to boil one mole of hydrogen chloride [@rossini1952, p. 549]. The dipoles can be only a part of it, and not the large one. The rest is the pull of clouds that lean.

## A chain that goes the wrong way

Here is the test that decides. In @ex:sha-chloromethanes you replaced the hydrogen atoms of methane by chlorine, one by one. The dipole moment goes up with the first chlorine and then falls back to zero. If the dipole ruled the boiling point, chloromethane should boil highest, and tetrachloromethane near methane.

| Molecule | Dipole moment (D) | Electrons | Boiling point (°C) |
| --- | --- | --- | --- |
| $\ce{CH4}$ | 0 | 10 | $-161.5$ |
| $\ce{CH3Cl}$ | 1.87 | 26 | $-24.2$ |
| $\ce{CH2Cl2}$ | 1.60 | 42 | 40 |
| $\ce{CHCl3}$ | 1.01 | 58 | 61.2 |
| $\ce{CCl4}$ | 0 | 74 | 76.7 |

Table: Methane with zero to four chlorine atoms. Dipole moments from [@nelson1967], boiling points from [@rossini1952, pp. 585 and 588].

It is the other way round, as you see in @fig:sti-chloromethanes. From the second row to the last the dipole falls to nothing, and the boiling point climbs by 101 degrees. Each chlorine adds 16 electrons and more surface, and this is worth more than the poles. The substance without any dipole moment boils highest of all.

::: figure fig:sti-chloromethanes {fig=p1-14-chloromethanes width=1}
Methane with zero to four chlorine atoms. (a) The dipole moment goes up and comes back to zero. (b) The boiling point climbs at each step. The values are those of the table.
:::

So this is how you rank two molecules, and how sure you may be:

1. Compare the size, that is the electrons and the touching surface. If one molecule is much larger, it boils higher. This is the safest step.
2. If the sizes are equal, compare the dipoles. The polar molecule boils higher, in most cases by some tens of degrees.
3. If one is larger and the other one more polar, say that you do not know, and look it up.

Now the two bottles of the opening. Ethanol has 1.69 D and dimethyl ether 1.30 D [@nelson1967]. Their sizes are equal and their dipoles are not far apart. From the seven pairs you would expect a gain of ten or thirty degrees for ethanol. It is 103. And formaldehyde, with 2.33 D, boils at $-19$ °C, while water, with only 1.85 D and a smaller molecule, boils at 100 °C. Something is still missing.

::: check chk:poles-that-turn
1. Two dipoles in one line are moved from 300 pm to 600 pm. What is left of their energy? What would be left for two ions?
2. The molecules $\ce{CO2}$ and $\ce{C3H8}$ have the same mass, 44 u. Is there a dipole-dipole force between two molecules of $\ce{CO2}$? Is there a pull at all?
3. Bromine monochloride, $\ce{BrCl}$, has a small dipole moment. Its mass lies between those of $\ce{Cl2}$ and $\ce{Br2}$. Where do you expect its boiling point, and what is your reason?
4. Why does the dipole-dipole force become weaker when a liquid is heated, even if the distances stay the same?
5. A student says: "$\ce{CHCl3}$ is polar and $\ce{CCl4}$ is not, so $\ce{CHCl3}$ boils higher." What did he forget?
:::
