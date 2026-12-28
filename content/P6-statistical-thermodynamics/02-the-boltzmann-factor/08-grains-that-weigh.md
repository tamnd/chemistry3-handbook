---
title: Grains that weigh
---

Does the factor hold for a thing that you can see? Shortly before 1910 Jean Perrin counted grains of a yellow resin in water. The grains do not all sink to the floor, and they do not spread evenly. P1 used his numbers to count the molecules in a mole (@sec:perrin-counts). You now take them for something else. You ask if the *factor* is right.

A grain at the height $y$ has the energy $mgy$, where $m$ is its mass less that of the water it pushes aside. The store is the water. So by @eq:bol-ratio the number of grains must fall by the same share for each step up:
$$ \frac{n(y)}{n(0)} = \mathrm{e}^{-mgy/(kT)}. $$

This is @eq:ato-perrin-column with one letter changed. In P1 it was a law of physics that we took over. Here it is a count of ways.

::: lab lab:bol-grains-that-weigh (Two sizes of grains) {kind=data data=P1/perrin-1909}

All the work is with numbers. Perrin made two such counts with grains of one resin. The first series had the larger grains, with the radius 0.212 µm [@perrin1913, p. 147]. The second had smaller ones, with the radius 0.14 µm [@perrin1910]. The numbers are relative. The largest or the smallest number of each series was set to 100.

| Larger grains, height in µm | 5 | 35 | 65 | 95 | |
| ------------------------------ | -----: | -----: | -----: | -----: | -----: |
| Grains | 100 | 47 | 22.6 | 12 | |

| Smaller grains, height in µm | 5 | 30 | 55 | 80 | 105 |
| ------------------------------ | -----: | -----: | -----: | -----: | -----: |
| Grains | 200 | 170 | 146 | 116 | 100 |

A cubic centimetre of the resin weighs 0.2067 g more than one of water. This was measured for the larger grains. Take it for both, since it is the same resin. The text gives 20 °C for the larger grains [@perrin1910], and it prints no temperature for the smaller ones. Take 20 °C for both, as in P1.

1. *One share for equal steps.* For each series divide each number by the one before it. Do you get the same share each time?
2. *A share for each micrometre.* From the first and the last number find $a$ in $n = n_0\,\mathrm{e}^{-ay}$ for both series.
3. *The price goes with the mass.* A grain is a sphere, so its mass goes as the cube of the radius. Which quotient of the two $a$ do you expect? Which one do you find?
4. *Now with today's $k$.* Compute $mg/(kT)$ for both grains. Compare it with your two $a$.
5. *Look for the culprit.* In step 4 something is wrong, in both series. Think of the four things that went in: radius, difference of the densities, temperature, counting. Which of them could spoil both series by nearly the same factor and leave step 3 as good as it is?

:::

Finish your own work first. @fig:bol-perrin-ratio has the points.

::: figure fig:bol-perrin-ratio {fig=p6-02-perrin-ratio width=1}
The logarithm of the number of grains against the height, for two sizes. Points: Perrin's counts [@perrin1910; @perrin1913]. Solid lines: from the first point to the last. Dashed lines: the Boltzmann factor with today's constant, at 20 °C. Our calculation.
:::

::: example ex:bol-grains (The larger grains)
The three shares are 0.47, 0.48 and 0.53. The third stands on the fewest grains. He counted 13,000 grains in all, so its error by chance is about 0.02. It is a little high but not absurd. From 100 to 12 over 90 µm the fall is
$$ \frac{\ln(100/12)}{90} = \qty{0.0236}{} $$
for each micrometre. Now from the grain. Its volume is $3.99\times10^{-20}$ m³. With the difference of the densities, 206.7 kg/m³, the mass that counts is $m = \qty{8.25e-18}{kg}$. One step of 30 µm costs the store
$$ m \times \qty{9.81}{m/s^2} \times \qty{3.0e-5}{m} = \qty{2.43e-21}{J}. $$
This is 0.60 $kT$, and
$$ \mathrm{e}^{-\qty{0.60}{}} = \qty{0.549}{}. $$
The factor says 0.55 for each step, and he found about 0.49.
:::

**One share.** The smaller grains give 0.85, 0.86, 0.79 and 0.86. Within what such counts can do, both series have one share for equal steps. That is the shape of the law, and it holds.

**The mass.** The smaller grains fall by 0.00693 for each micrometre. The quotient is $0.00693/0.0236 = 0.294$. The cube of the radii gives $(0.14/0.212)^3 = 0.288$. The two agree to 2 %. A radius of "0.14" could just as well be 0.139 or 0.141, and so we could not ask for more. A grain with a third of the mass has a third of the price.

**The constant.** Today's $k$ gives 0.0200 for the larger grains and 0.0058 for the smaller ones. Both measured falls are steeper, by 18 % and by 20 %. In a table of Perrin's time this made the number of molecules 18 % too large.

**The culprit.** Counting errors would push the two series in different directions. The temperature would have to be 45 or 50 degrees lower, and then the water is ice. A larger difference of the densities would do it, for both series at once: 0.244 g for each cubic centimetre, and not 0.207. For the resin itself this is an error of only 3 %. So would a radius that is about 6 % too small in both. The data cannot tell which of the two it was. But they do tell that the *law* is right and one *input* is wrong. That is worth more than a single good number.

## Read it as a thermometer {#sec:bol-lab-thermometer}

What would somebody say who believes all inputs and uses the grains as a thermometer? By @eq:bol-read-t the larger grains give 249 K and the smaller ones 244 K. Liquid water at $-24$ °C, twice, and in good agreement. Two thermometers with the same fault agree with each other. Remember this when two methods in a paper support each other, and look for what they share.
