---
title: How long is the start?
---

**A lab on paper.** All numbers here are from real runs, which other people did and gave away for free [@frere2023]. You need a calculator or a spreadsheet.

## The question

Each book says: measure the *initial* rate. The law of the enzyme holds at the start, when S has hardly fallen. But what is "hardly"? Five percent? Twenty? And if you wait too long, *which* of the two constants goes wrong, and in which direction? Guess before you go on.

::: lab lab:hel-long-enough (How long is the start?) {kind=data data=frere-enzyme}

An enzyme of a bacterium opens a ring in a yellow dye, and the dye turns red. A spectrophotometer followed the colour for a minute, in 18 runs with five amounts of the dye. The amount of enzyme was the same in all of them, 0.6 *nano*mol/L.

The table has the mean of the runs with the same start. The numbers are the product in µmol/L that was made in the first 6, 12, 24, 48 and 60 seconds.

| $[\mathrm{S}]_0$, µmol/L | 6 s | 12 s | 24 s | 48 s | 60 s |
| --- | --- | --- | --- | --- | --- |
| 11.2 | 0.83 | 1.63 | 3.09 | 5.52 | 6.51 |
| 22.3 | 1.40 | 2.75 | 5.28 | 9.70 | 11.58 |
| 35.2 | 1.76 | 3.49 | 6.78 | 12.72 | 15.35 |
| 52.5 | 1.99 | 4.04 | 7.89 | 15.21 | 18.62 |
| 64.3 | 2.33 | 4.56 | 9.02 | 17.39 | 21.38 |

**Your work.**

1. **Is the law fair here?** Compare the enzyme with the smallest $[\mathrm{S}]_0$. Use @eq:hel-error.
2. **How far did each run go?** For the thinnest and the thickest solution, compute the share of S that is gone after 6, 24 and 60 s.
3. **Pretend.** Divide each column by its time and call the result "initial rate", in µmol/L per minute. For three columns draw $[\mathrm{S}]_0/r$ against $[\mathrm{S}]_0$, and read $r_\mathrm{max}$ and $K_\mathrm{M}$.
4. **Compare.** Which of the two constants moved with the time, and which hardly did? Say in one sentence why.
5. **Do it right.** Use the law that counts S as it falls (@eq:fad-busy-time). Divided by the time it says
$$ \frac{[\mathrm{P}]}{t} = r_\mathrm{max} - K_\mathrm{M}\,\frac{1}{t}\ln\frac{[\mathrm{S}]_0}{[\mathrm{S}]_0 - [\mathrm{P}]}. $$ {#eq:hel-integrated}
For the same three columns draw the left side against the last factor. What are the constants now?
6. **The turns.** Compute $k_\mathrm{cat}$, the number of molecules that one enzyme splits in a second when it is full.
7. **A rule for the next time.** Write one sentence: how long may the start be?

:::

## Compare

Do your own work first. These are our numbers, with a ruler in place of a fit.

- **Fair?** The enzyme is 0.0006 µmol/L and the dye at least 11. The error of the law is about 0.002 percent. Forget it.
- **How far?** The thinnest solution has lost 7, 28 and 58 percent. The thickest has lost 4, 14 and 33. So one time is *not* the same start for all of them.
- **Two ways through the same table:**

| Time | $r_\mathrm{max}$, as if initial | $K_\mathrm{M}$, as if initial | $r_\mathrm{max}$, @eq:hel-integrated | $K_\mathrm{M}$, @eq:hel-integrated |
| --- | --- | --- | --- | --- |
| 6 s | 35.0 | 35 | 34.2 | 33 |
| 12 s | 35.1 | 36 | 34.1 | 32 |
| 24 s | 35.9 | 40 | 33.7 | 32 |
| 48 s | 37.8 | 49 | 32.9 | 30 |
| 60 s | 39.1 | 55 | 32.4 | 29 |

(The first is in µmol/L per minute, the second in µmol/L. A fit gives an uncertainty of 2 to 3 for $r_\mathrm{max}$ and of 2 to 6 for $K_\mathrm{M}$.)

- **Which one moved?** $K_\mathrm{M}$ went from 35 to 55, and $r_\mathrm{max}$ by a tenth. The thin solutions run out first, so *their* mean rates fall most. The curve gets too low on the left, and it looks as if the enzyme needed more S to be half full. The top is made by the thick solutions, and they hardly noticed (@fig:hel-data-lab-how-long).
- **Done right**, 6 seconds and 60 seconds say the same within the uncertainty.
- **The turns.** $33/60$ = 0.55 µmol/L in a second, divided by 0.0006 µmol/L, is about 900 turns in a second. The authors have 920 ± 40, and $K_\mathrm{M}$ = 31 ± 3.

::: figure fig:hel-data-lab-how-long {fig=p4-11-data-lab-how-long width=1}
Left: the mean rate against S, for the first 6 seconds and for the first 60. Right: $K_\mathrm{M}$ against the time, from the wrong way and from the right way. Points from the 18 runs of [@frere2023], computed for the book.
:::

**What this rules out.** "The start may be as long as you like, if the curve still fits." It does fit! The points of the 60 seconds lie on a fine curve, with a wrong $K_\mathrm{M}$. A good fit is no witness for the start.

**What it does not show.** The dye runs away from this enzyme without a brake. If the product stays in the pocket, even @eq:hel-integrated goes wrong, and only short times or product at the start can help (@sec:hel-product-stays).

And a rule? With 28 percent of the thinnest solution gone, $K_\mathrm{M}$ is about a sixth too large. With 15 percent gone you do not see the error any more behind the noise. So look at your *thinnest* solution. It decides how long the start is.

## Change one thing

In `data/P4/frere-enzyme` are the readings of all 18 runs, one each 3 seconds.

- Take one run with much dye and follow it for the whole minute. One run passes through many values of S. Can you get both constants from this one run?
- Leave out the thinnest solution. How do the constants from 60 seconds change?
