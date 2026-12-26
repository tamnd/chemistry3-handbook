# Citation

Yuki Niimura and Koji Hasegawa, "Evaporation of droplet in mid-air: Pure and binary droplets in single-axis acoustic levitator", *PLoS ONE* 14, e0212074 (2019), <https://doi.org/10.1371/journal.pone.0212074>. The book reference is `niimura2019`.

This is a data set to analyse. It is not a recipe.

## What the numbers are

Drops of one liquid hung in the air of a laboratory, held by loud ultrasound. A fast camera took their size. The share `surface_left` is $(d/d_0)^2$, the square of the width divided by its first value.

| File | What it holds |
| --- | --- |
| `extract/drops.csv` | the drop, the time in seconds, and the share of the surface that is left |
| `extract/runs.csv` | the first width of each drop in mm, the air of the room in °C, and its relative humidity in percent, as the captions and the table of the paper give them |

## How they were read

The paper has no table of the points, so the points were read from its pictures. Water and ethanol come from Figure 5, where each has a point every 5 s; every second one is kept. Hexane comes from Figure 3, where the triangles lie on top of each other; the lower edge of a triangle was read where it can be seen. A program found the middle of each mark, and the scale comes from the ticks of the axes. Between 10 and 40 s the rings of ethanol touch other marks in Figure 5, so these four values were compared by eye with Figure 3. No person has compared the table with the pictures yet.

Figure 3 and Figure 5 do not agree on the marks of ethanol and methanol. In Figure 3 the open rings are named methanol, and in Figures 4 and 5 they are named ethanol. We follow Figures 4 and 5, because Figure 4 has the temperature of the ethanol drop beside its curve.

## Uncertainty

- Our reading is good to about 0.01 in the share.
- The authors give an error below 3 % for the width. So the share has up to 6 %.
- The room had 25 °C, give or take 2 °C, and the humidity was 50 %, give or take 10 %. For a drop of water the humidity is the largest error by far.
- The captions name the humidity for the ethanol run only. For water and hexane we write the same 50 %.
- In the first 40 s the water drop shows a share above 1. It did not grow; this is the size of the error.
