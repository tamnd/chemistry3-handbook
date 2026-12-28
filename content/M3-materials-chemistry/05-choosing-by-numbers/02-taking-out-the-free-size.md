---
title: Taking out the free size
---

The free size stands in two places. It makes the part stiffer, and it makes the part heavier. If you can compute it from the first sentence, you can put it into the second one, and then it is gone. What remains is a mass that depends on the material only.

We do this three times, for a rod that is pulled, for a pole that is bent and for a plate that is bent. The steps are the same each time. The result is not.

## A rod in a pull {#sec:idx-rod-pulled}

::: derivation der:idx-rod (The lightest rod that is stiff in a pull) {lean="none: two lines of algebra with positive numbers"}
A rod of the length $L$ and the section $A$ is pulled with the force $F$. From $\sigma = E\varepsilon$ we have $F/A = E\,\delta/L$, so its stiffness is $S = F/\delta = EA/L$.

*The limit gives the free size.* $A = SL/E$.

*The aim.* $m = \rho A L$.

*Put the first into the second.*

$$
m = S L^2 \cdot \frac{\rho}{E}
$$ {#eq:idx-rod}
:::

Look at the two parts of this equation. $SL^2$ is the job. It is the same for all materials, and nobody can choose it. $\rho/E$ is the material, and here nothing of the job is left. So the lightest rod is made of the material with the largest

$$
M_1 = \frac{E}{\rho}.
$$ {#eq:idx-m1}

This is what one would have guessed: stiff and light, one divided by the other. Now compute it for some metals.

::: example ex:idx-three-slopes (Four metals with one value)
*Steel 1025 has $E = 200$ GPa and $\rho = 7.86$ g/cm³. The aluminium alloy 6061-T6 has 68.3 GPa and 2.71 g/cm³. The titanium alloy Ti-6Al-4V has 110 GPa and 4.43 g/cm³. The magnesium alloy AZ31B-H24 has 44.8 GPa and 1.77 g/cm³ [@milhdbk1994a; @milhdbk1994b]. Compute $M_1$ for all four.*

*Do.* In GPa and g/cm³ we get $200/7.86 = 25.4$, then $68.3/2.71 = 25.2$, then $110/4.43 = 24.8$, and $44.8/1.77 = 25.3$.

*Look back.* The moduli differ by a factor of more than four, and still the four values agree within three percent. In a rod that is pulled, these metals are *equally good*. "Steel is stiffer, so a frame of steel is lighter" is wrong, and so is "aluminium is lighter, so a frame of aluminium is lighter". Is there a reason behind it? We know of no simple one. We take it as a fact about these four, and copper, with 12.3, does not follow it.
:::

## A pole that is bent {#sec:idx-pole-bent}

Now the job of the bet. When a pole is bent, the upper side gets shorter and the lower side gets longer, as in the middle of @fig:idx-three-views. In between lies a row that keeps its length. A thread near this row does almost nothing. A thread far out is stretched a lot, and it also pulls with a long lever. So the material counts *twice* for its distance from the middle, once for the stretch and once for the lever.

The number that adds this up for a whole section is the *second moment of area* $I$. For a full round pole with the radius $r$ it is

$$
I = \frac{\pi r^4}{4}.
$$ {#eq:idx-round}

Two of the four powers of $r$ come from the area, and two from the distance. And a pole on two supports with a load in the middle has the stiffness

$$
S = \frac{48\,E\,I}{L^3}.
$$ {#eq:idx-three-point}

We take this formula from the books on beams and do not derive the 48 here. But test it. The unit is $\unit{N/m^2}\times\unit{m^4}/\unit{m^3} = \unit{N/m}$, as it must be. And a longer pole is less stiff, much less: twice the length gives an eighth.

::: derivation der:idx-pole (The lightest pole that is stiff when it is bent) {lean="none: algebra with positive numbers, the beam formula is stated"}
*The limit gives the free size.* Put $I$ into $S$, and you have $S = 12\pi E r^4/L^3$. Solve it for $r^2$, because $r^2$ is what we need next:

$$r^2 = \left(\frac{S L^3}{12\pi E}\right)^{1/2}$$

*The aim.* $m = \rho\,\pi r^2 L$.

*Put the first into the second.*

$$
m = \left(\frac{\pi S L^5}{12}\right)^{1/2} \cdot \frac{\rho}{E^{1/2}}
$$ {#eq:idx-pole}
:::

::: figure fig:idx-two-to-one {fig=m3-05-from-two-equations-to-one width=1}
The radius is in both equations. When it is gone, the job and the material stand side by side, and each has its own bracket.
:::

There is the root. The best material for a bent pole has the largest

$$
M_2 = \frac{E^{1/2}}{\rho}.
$$ {#eq:idx-m2}

Why does the modulus count less here? Because thickness is such a strong tool. A pole with half the modulus does not need twice the section. It needs only 1.4 times the section, since each bit of extra thickness makes it so much stiffer. The *density* you pay in full.

::: definition def:idx-index (Performance index) {concept=performance-index lean="none: a definition of a word, with nothing to prove"}
A **performance index** is the part of the equation for the aim that has only properties of the material in it, written so that a larger value is better. It belongs to one job: to one function, one limit, one aim and one free size.
:::

::: example ex:idx-tent-pole (The bet)
*Supports 0.50 m apart, 100 N in the middle, 10 mm of bending. How thick and how heavy is the full round pole of steel, and how heavy are the others?*

*What you know.* $S = \qty{1.0e4}{N/m}$ and $L = \qty{0.50}{m}$.

*Plan.* Compute $I$ from @eq:idx-three-point, then $r$, then $m$. For the other materials use the index.

*Do, for steel.*

$$I = \frac{SL^3}{48E} = \frac{\qty{1.0}{}\times10^4 \times \qty{0.125}{}}{48 \times 200\times10^9}\ \unit{m^4} = \qty{1.30e-10}{m^4}$$

$$r = \left(\frac{4I}{\pi}\right)^{1/4} = \qty{3.59}{mm}, \qquad m = \qty{7.86}{} \times \pi \times \qty{0.359}{}^2 \times 50 = \qty{159}{g}$$

*Do, for pine.* The job is the same, so the masses go as $1/M_2$. For steel $M_2 = \sqrt{200}/7.86 = 1.80$, and for pine $\sqrt{9.2}/0.46 = 6.59$. So the pole of pine has $159 \times 1.80/6.59 = 43$ g.

| Material | $E$ / GPa | $\rho$ / g cm⁻³ | $M_2$ | Diameter / mm | Mass / g |
| --- | ---: | ---: | ---: | ---: | ---: |
| steel 1025 | 200 | 7.86 | 1.80 | 7.2 | 159 |
| titanium alloy Ti-6Al-4V | 110 | 4.43 | 2.37 | 8.3 | 121 |
| aluminium alloy 6061-T6 | 68.3 | 2.71 | 3.05 | 9.4 | 94 |
| magnesium alloy AZ31B-H24 | 44.8 | 1.77 | 3.78 | 10.4 | 76 |
| lodgepole pine | 9.2 | 0.46 | 6.59 | 15.5 | 43 |
| carbon fibre in resin | 181 | 1.6 | 8.41 | 7.4 | 34 |

*Look back.* The stick of pine is twice as thick as the rod of steel, and it has 27 percent of its mass. The unit of $M_2$ is odd, $\unit{GPa^{1/2} cm^3/g}$. It does not matter. We only use the *ratio* of two values, and a ratio has no unit.
:::

So the second friend wins, by a factor of almost four. Take out your prediction. Did you choose the quarter? If you chose "just as heavy", you were in good company, because in a *pull* pine is indeed no better than steel: $M_1$ is 20.0 against 25.4.

The values of the wood are for small clear pieces with no knots, along the grain [@woodhandbook2021]. A real stick has knots. And the name of this tree has a story. People of the Rocky Mountains built their lodges with its tall straight trunks, and so it is called the *lodgepole* pine [@wikipedialodgepole2026]. They had won the bet long before anybody wrote a formula.

## A plate that is bent {#sec:idx-plate-bent}

::: derivation der:idx-plate (The lightest plate that is stiff when it is bent) {lean="none: algebra with positive numbers, the beam formula is stated"}
A shelf has a fixed length $L$ and a fixed depth $b$. Only its thickness $t$ is free. For such a flat section $I = b t^3/12$, and @eq:idx-three-point gives $S = 4Ebt^3/L^3$.

*The limit gives the free size.* $t = \left(\dfrac{S L^3}{4Eb}\right)^{1/3}$.

*The aim.* $m = \rho\, b\, t\, L$.

*Put the first into the second.*

$$
m = L^2 b^{2/3}\left(\frac{S}{4}\right)^{1/3} \cdot \frac{\rho}{E^{1/3}}
$$ {#eq:idx-plate}
:::

Now it is a cube root, and the index is

$$
M_3 = \frac{E^{1/3}}{\rho}.
$$ {#eq:idx-m3}

You can see where the roots come from without any algebra. Take twice the mass and ask how much stiffer the part has become.

::: figure fig:idx-free-size {fig=m3-05-free-size-decides width=1 interactive=free-size-decides}
Three parts, and what twice the mass does. A rod in a pull becomes twice as stiff. A pole becomes four times as stiff, because it grows in width and in height. A plate becomes eight times as stiff, because all the new material goes on top. In the moving figure you choose the part and its mass.
:::

The rule is short. When the stiffness goes with the mass to the power $n$, the index has the $n$th root of the modulus. The more the free size helps, the less you need a stiff material, and the more a *light* one is worth.

::: figure fig:idx-three-ratios {fig=m3-05-three-ratios width=1}
Seven solids and three indices, each compared with steel. St steel 1025, Ti titanium alloy, Al aluminium alloy, Mg magnesium alloy, Ao dense alumina [@munro1997], Pi lodgepole pine, CF carbon fibre in resin along the fibre [@wikipediaspecificmodulus2026].
:::

## No list is the right one {#sec:idx-no-list}

Follow the thick lines in @fig:idx-order. Steel stands in the third place for a rod in a pull, and in the last place for a plate. Pine goes the other way, from the last place to the first. Nothing has happened to the materials. Only the job has changed.

::: figure fig:idx-order {fig=m3-05-order-changes width=1}
The same seven solids in three orders. The number beside the letters is the index for that job.
:::

So a question like "what is the best material?" has no answer, and it is not because we know too little. The question is not finished. Say the job, and there is a list. For a part with another free size, you make a new one, with the same three steps:

1. write the limit as an equation, and solve it for the free size;
2. write the aim as an equation;
3. put the first into the second, and look at what stays of the material.

::: check chk:idx-derive
::: figure fig:idx-check-free {fig=m3-05-check-what-is-free width=1}
Four parts. "Slope" asks for the root: 1, 2 or 3 for $E$, $E^{1/2}$ or $E^{1/3}$.
:::

::: figure fig:idx-check-shelf {fig=m3-05-check-derive-for-a-shelf width=1}
A shelf for books.
:::

1. Fill in the two columns of @fig:idx-check-free. All four parts must be stiff and light.
2. The shelf in @fig:idx-check-shelf is made of white oak, $E = 12.3$ GPa and $\rho = 0.76$ g/cm³ [@woodhandbook2021]. Somebody offers a shelf of aluminium alloy that bends equally little. Which one is lighter, and by which factor?
3. In @eq:idx-pole the length stands with the power $5/2$. Does a longer pole change the *order* of the materials?
4. Somebody uses $E/\rho$ for a tent pole. Which materials does this mistake treat too well?
:::
