---
title: A film runs down
---

Now back to the spoon. A layer of syrup hangs on a wall, and its own weight pulls it down. One side sticks to the wall. The other side touches only air. How fast does it run, and how thin does it get?

## The curve of the speed {#sec:vsc-film-profile}

Before any formula, guess the curve. At the wall the speed is zero. At the free face the air holds back almost nothing, so hardly any momentum goes over there. No flux means no slope. So the curve must start level at the free face and end at zero at the wall. In between, each slice adds its weight to the flux, and the curve gets steeper and steeper (@fig:vsc-film-profile).

::: figure fig:vsc-film-profile {fig=t2-02-film-profile width=1}
A film of syrup, 1 mm thick, on an upright wall. On the left is the free face, where the speed is greatest and the curve is level. On the right is the wall. The mean speed is two thirds of the greatest.
:::

Measure $x$ from the free face towards the wall. The film has the thickness $\delta$.

::: theorem thm:vsc-film (The falling film) {lean="none: a result about a model of a liquid; the derivation stands below"}
A smooth, steady film of the thickness $\delta$ on an upright wall has the speed
$$ u(x) = \frac{\rho g}{2\eta}\,(\delta^2 - x^2) . $$ {#eq:vsc-film-profile}
It is greatest at the free face, and the mean speed is two thirds of this:
$$ u_\mathrm{face} = \frac{\rho g\,\delta^2}{2\eta},\qquad \bar u = \frac{\rho g\,\delta^2}{3\eta} . $$ {#eq:vsc-film-mean}
:::

::: derivation der:vsc-film (The film from its slices) {lean="none: a shell balance and two integrals"}
1. The balance of the slice gives $\mathrm{d}\tau_\mathrm{s}/\mathrm{d}x = \rho g$ (@sec:vsc-shell). At the free face $\tau_\mathrm{s} = 0$. So $\tau_\mathrm{s} = \rho g\,x$: at each place the flux is the weight of all the film outside of it.
2. Newton's law turns the flux into a slope: $\mathrm{d}u/\mathrm{d}x = -\rho g\,x/\eta$.
3. Integrate. $u = C - \rho g\,x^2/(2\eta)$ with a number $C$.
4. The liquid sticks to the wall, so $u = 0$ at $x = \delta$. This gives $C = \rho g\,\delta^2/(2\eta)$.
5. The mean of $\delta^2 - x^2$ from 0 to $\delta$ is $\delta^2 - \delta^2/3 = \tfrac23\,\delta^2$. This gives the mean speed.
:::

::: example ex:vsc-film (Two films of syrup)
A film of syrup is 1.0 mm thick. With 1286 kg/m³ and 58.5 mPa s the speed at its face is
$$ u_\mathrm{face} = \frac{1286\times\qty{9.81}{}\times(\qty{1.0e-3}{})^2}{2\times\qty{0.0585}{}}\ \text{m/s} = \qty{0.108}{m/s} , $$
and the mean is 0.072 m/s. A film of half the thickness has a quarter of it: 0.027 and 0.018 m/s.

*Look back.* A film of 0.1 mm has a hundredth of the speed, 1 mm in a second at its face. Thin films hold themselves. This is the first half of the answer to the question of the spoon.
:::

Would the same formula do for water? For 1 mm of water it gives 4.9 m/s. The numbers are easy to put in, but the formula holds only for a smooth flow, and such a film of water would not be smooth. In @sec:vsc-reynolds you will find a test that says so before you use a formula.

## Why the last of it never seems to leave {#sec:vsc-drain}

On a spoon nobody pours new syrup from above. The film drains, so it gets thinner, and a thinner film runs slower. The less there is, the longer it stays.

::: derivation der:vsc-drain (How thick is the film after a time?) {lean="none: a balance for a film that changes slowly"}
1. Through one metre of the width of the wall runs in each second the volume $\delta\,\bar u = \rho g\,\delta^3/(3\eta)$.
2. A small bump in the film runs down as a bump. Where the film has the thickness $\delta$, a step $\Delta\delta$ more brings $\rho g\,\delta^2/\eta\times\Delta\delta$ more volume in a second. So the place with the thickness $\delta$ moves down with the speed $\rho g\,\delta^2/\eta$.
3. All thicknesses start at the upper edge at the time zero. After the time $t$ the thickness $\delta$ has come to the depth $z = \rho g\,\delta^2 t/\eta$.
4. Turn this round:
$$ \delta(z,t) = \sqrt{\frac{\eta\,z}{\rho g\,t}} . $$ {#eq:vsc-drain}
5. The mean thickness from the upper edge down to the depth $z$ is two thirds of the thickness at $z$, because the mean of a root is two thirds of its last value.
:::

The film is thin at the top and thick at the bottom, and its shape is half of a parabola that lies on its side (@fig:vsc-film-on-sheet-shape). With the time it only gets thinner, by the *root* of the time.

::: figure fig:vsc-film-on-sheet-shape {fig=t2-02-film-on-sheet-shape width=1}
Syrup on a sheet of 10 cm after 30 s, 2 minutes and 8 minutes. The thickness is drawn five hundred times too large. Each curve has four times the time of the one before, and half the thickness.
:::

::: example ex:vsc-drain (A sheet that drains)
A sheet of 10 cm by 10 cm comes out of syrup, with syrup on both sides. How much hangs on it after one minute? At the lower edge the film has
$$ \delta = \sqrt{\frac{\qty{0.0585}{}\times\qty{0.10}{}}{1286\times\qty{9.81}{}\times60}}\ \text{m} = \qty{88}{\micro m} . $$
The mean is two thirds of this, 59 µm. On 200 cm² this is 1.2 cm³, and 1.5 g.

| time in s | 30 | 60 | 120 | 240 | 480 |
| --- | ---: | ---: | ---: | ---: | ---: |
| mean film in µm | 83 | 59 | 41 | 29 | 21 |
| syrup on the sheet in g | 2.1 | 1.5 | 1.1 | 0.75 | 0.53 |

*Look back.* From one minute to four the mass falls to a half. From four minutes to sixteen it falls to a half again. There is no last drop.
:::

::: figure fig:vsc-film-gets-thin {fig=t2-02-film-gets-thin width=1 interactive=vsc-film-gets-thin}
The mean film on a sheet of 10 cm against the time, for syrup and for water. The curve falls fast at first and then hardly at all. On screen a slider moves the time.
:::

Here is the rest of the answer. The spoon still shines after ten minutes because each loss makes the film thinner, and a thinner film runs slower. What is left lies close to the wall, where hardly anything moves. With water the same law holds, and the film is seven times thinner. After a minute it is 9 µm on average. Then it dries, and syrup does not.

This law has uses. You will weigh such a film in @sec:vsc-lab-question and get the viscosity from it. And when a painter is unhappy, it is because of this law, too.

::: figure fig:vsc-paint-and-runs {fig=t2-02-paint-and-runs width=1}
Two coats of the same paint. The thin one dries before it has moved. The one of twice the thickness runs four times as fast, and it makes tears.
:::

A coat of paint is a film on a wall. Twice the thickness gives four times the speed, and it dries more slowly. So two thin coats are better than one thick one. What else a good paint can do, you find in @sec:vsc-start-stress.

::: check chk:a-film-runs-down
1. A film gets three times as thick. What happens to its speed at the face, and what to the volume that runs down in a second?
2. A bottle of syrup stands on its head and drains. After 10 minutes 6 g still hang on the glass. When will it be 3 g?
3. At which place in the film is the shear stress greatest, and how large is it for a film of 1 mm of syrup?
:::
