---
title: Rates from a Table
---

There are open data bases in which people collect the numbers of glowing proteins. Most of them print a yield and a lifetime. They do not print the two rate constants, although these say more to a chemist. In this lab you add the missing columns.

::: lab lab:jab-rates-from-a-table (The two missing columns) {kind=data data=glowing-proteins}

You need paper, a pencil and a calculator. The numbers were measured by others. No lamp is needed.

| Molecule | $\Phi_\mathrm{f}$ | $\tau$, ns | $k_\mathrm{f}$, s⁻¹ | $k_\mathrm{nr}$, s⁻¹ | $\tau_\mathrm{n}$, ns |
| --- | --- | --- | --- | --- | --- |
| quinine in acid | 0.546 | 19.2 | ______ | ______ | ______ |
| EGFP | 0.60 | 2.6 | ______ | ______ | ______ |
| mTurquoise2 | 0.93 | 4.0 | ______ | ______ | ______ |
| mVenus | 0.64 | 2.7 | ______ | ______ | ______ |
| [Ru(bpy)₃]²⁺ in water | 0.028 | 650 | ______ | ______ | ______ |

1. *Cover* the table of @sec:jab-five-molecules with a sheet of paper. Compute the three missing columns with @eq:jab-natural and @eq:jab-dark.
2. *Test each row.* The sum $k_\mathrm{f} + k_\mathrm{nr}$ must be $1/\tau$.
3. *Draw the plane.* Put $\log_{10}k_\mathrm{f}$ to the right, from 4 to 9, and $\log_{10}k_\mathrm{nr}$ upward, from 6 to 9. Mark the five points.
4. *Draw the line* on which half of the photons come back. Which molecules lie below it?
5. *Give advice.* For each molecule: what would you change to get more light from 100 photons? Would a quicker glow help more, or a slower loss?
6. *Doubt.* The yield of mTurquoise2 is given as 0.93. Let it be 0.92 or 0.94. In which range lies $k_\mathrm{nr}$? And $k_\mathrm{f}$?

:::

## What you should find {#sec:jab-what-you-should-find}

The three natural lifetimes of the proteins lie close together: 4.3 ns for EGFP and mTurquoise2, and 4.2 ns for mVenus. This is a finding, and the table did not say it. *In all three the light is equally quick.* What makes one brighter than the other in the yield is the loss. For quinine $\tau_\mathrm{n}$ is 35 ns, and for the complex of ruthenium it is 23,000 ns.

The line for one half is $k_\mathrm{f} = k_\mathrm{nr}$, and on the plane with two scales of powers of ten it goes up at 45 degrees. Quinine, EGFP and mVenus lie a little below it, mTurquoise2 far below, and the complex of ruthenium far above.

The advice is different for each. With mTurquoise2 there is hardly anything left to win, seven photons of a hundred. With the complex of ruthenium the light is so slow that a chemist would try to make *it* quicker. To halve the loss would only bring the yield from 2.8 to 5.4 %. A glow ten times as quick would bring it to 22 %.

And the doubt: with 0.92 the loss is 2.0 × 10⁷, with 0.94 it is 1.5 × 10⁷ s⁻¹. One hundredth in the yield moves $k_\mathrm{nr}$ by a seventh, and $k_\mathrm{f}$ by only a hundredth. *When a yield is near 1, the loss is the badly known number.*
