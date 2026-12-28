# Citation

Antoine Monier and co-workers, data to *Soap Film Drainage Using a Centrifugal Thin Film Balance*, Zenodo, <https://zenodo.org/records/17583548>, read on 2026-12-28. The book reference is `monier2026data`. The article is open as a manuscript, <https://arxiv.org/abs/2511.08194>, and its reference is `monier2026`.

The numbers of `extract/thickness.csv` come from the last four columns of one file of the record, `h_r_t_csv.csv`.

## What it holds

An experiment. A flat, round film of soap water in a frame with a radius of 30 mm turned about its middle at 30 radians per second. The water had 5.6 g/L of sodium dodecyl sulfate and a viscosity of 1 mPa s. The turning drives the water outwards, as weight drives it down in an upright film. The chamber was closed and humid. The authors read the thickness from the dark and bright rings in the light that came back.

| Column | Meaning |
| --- | --- |
| `place` | `edge`, at the frame (in the article $h_R$); or `border`, at the ring between the quiet middle and the outer zone (in the article $h_b$) |
| `time_s` | time after the start of the turning, in seconds |
| `thickness_um` | thickness of the film, in micrometres |

## Uncertainty

- The file gives no uncertainty. The thickness comes in steps of one ring, about 0.14 µm, and it is printed with one digit after the point. So a value is not better than about 0.05 µm by the rounding.
- The whole scale hangs on one count: the authors take the last bright green ring before the black film as their first step.
- The record holds other speeds and other viscosities as well. We left them out.
