---
title: Light Water from Heavy Water
---

**Not yet tested by a person.** The nine lines are measured. All other numbers are computed by us. No reader has done this lab yet.

## The question

In @sec:nmd-turn-the-page we went from light water to heavy water. Now you go the other way. Take the three lines of $\ce{D2O}$, find the springs, and foretell the three lines of $\ce{H2O}$. You know these lines by now. What you do not know is on which side your forecast will miss them.

Think of @sec:nmd-one-percent and write it down: My three forecasts will be too ______ by about ______ percent.

::: lab lab:nmd-foretell-light-water (Springs from D, lines for H) {kind=data data=water-light-and-heavy}

You need a pencil and a calculator. The work takes about an hour. For task 6 you need a computer. Heavy water is only a row of numbers here.

The three lines of $\ce{D2O}$ in the gas are 2671.46 (in step), 1178.33 (bend) and 2788.05 cm⁻¹ (against each other) [@nistwatervib2026].

1. **Squares.** Divide each line by 130.279 and square it. You get $\lambda_1$, $\lambda_2$ and $\lambda_3$. Keep five digits.
2. **First spring.** From @eq:nmd-water with the row for D compute $k - k_{12} = \lambda_3/b$.
3. **The other two.** Compute the product $pq = \lambda_1\lambda_2/2c$. Then $p$ comes from the sum: $a\,p^2 - (\lambda_1 + \lambda_2)\,p + 2b\,(pq) = 0$. Take the larger solution, and compute $q$ and then $k$ and $k_{12}$.
4. **Forecast.** Put your springs into the same equations with the row for H. Compute the three lines of $\ce{H2O}$.
5. **Turn the page.** Compare with 3656.65, 1594.59 and 3755.79 cm⁻¹. By how many percent are you off, and to which side?
6. **Half and half.** For HDO there is no such short formula. Type this program, with your $k$, $k_{12}$ and $q$ in the first line:

```python
import numpy as np
k, k12, q = 767.0, -9.4, 70.26
m1, m2, mO, c, s = 1.00783, 2.01410, 15.9949, np.cos(np.radians(104.5)), np.sin(np.radians(104.5))
F = np.array([[k, k12, 0], [k12, k, 0], [0, 0, q]])
G = np.array([[1/m1 + 1/mO, c/mO, -s/mO],
              [c/mO, 1/m2 + 1/mO, -s/mO],
              [-s/mO, -s/mO, 1/m1 + 1/m2 + 2*(1 - c)/mO]])
print(130.279 * np.sqrt(np.sort(np.linalg.eigvals(G @ F))))
```

With the springs of light water, which stand in it now, it prints 1395, 2697 and 3709. What does it print with yours? Which of your three numbers is the best, and why just this one?

:::

The table $\mathbf G$ in the program is the table of masses, written for the two bonds and the angle and not for the nine directions of the atoms. It does the work of $\mathbf M^{-1}$ in @law:nmd-secular.

## What we found

Do your own work first.

| | Springs from $\ce{H2O}$ | Springs from $\ce{D2O}$ |
| --- | ---: | ---: |
| $k$, N/m | 767.0 | 784.3 |
| $k_{12}$, N/m | −9.4 | −12.7 |
| $q$, N/m | 70.26 | 72.23 |
| $k_\theta$, aJ/rad² | 0.645 | 0.663 |

On the way there you should have met $\lambda$ = 420.5, 81.8 and 458.0, and $pq$ = 55,733.

| Line of $\ce{H2O}$ | Forecast | Measured | Off by |
| --- | ---: | ---: | ---: |
| in step | 3690.4 | 3656.65 | +0.9 % |
| bend | 1616.7 | 1594.59 | +1.4 % |
| against each other | 3805.1 | 3755.79 | +1.3 % |

@fig:nmd-lab-lines shows the measured lines of both.

::: figure fig:nmd-lab-lines {fig=p5-06-data-steam-and-heavy-steam width=1}
The three lines of light and of heavy water [@nistwatervib2026] and the strengths of light water [@cccbdbfundamentals2022]. For heavy water our source has no strengths, so its lines are drawn with equal heights.
:::

**What the data say.** Now all three are too *high*. Heavy water has the stiffer springs, or so it seems. But the electrons are the same, so the true valley is the same as well. The difference is the tired bond: H swings farther and feels more of the tired part. A spring from such a line is a mean over the way that the atom goes, and not a property of the bottom of the valley.

**The half and half molecule.** With the springs of $\ce{D2O}$ we get 1414, 2727 and 3751 cm⁻¹. Found are 1402.20, 2726.73 and 3707.47. The O-D line is right to one part in ten thousand, and the O-H line is 1.2 percent too high. With the springs of $\ce{H2O}$ it is the other way round: the O-H line is right, and the O-D line is 1.1 percent too low. Each spring knows the atom that it was made with.

**What the data do not say.** Three lines and three springs always fit. That the model is good follows only from the lines that were foretold. And nothing here tells you *why* a bond has 767 and not 500 N/m. This is a question to the electrons, in Q6.

**Change one thing.** Take the mean of the two sets of springs, and foretell all nine lines. How large is your largest mistake now? (We get 0.7 percent.)
