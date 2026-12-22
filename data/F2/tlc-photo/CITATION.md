# Citation

Minciw20, "Thin layer chromatography under UV lamp", photograph, Wikimedia Commons, https://commons.wikimedia.org/wiki/File:Thin_layer_chromatography_under_UV_lamp.jpg, read on 2026-12-23. The picture is in this book as `photos/tlc-under-uv.jpg`, not changed, 772 by 1692 pixels.

## Files

- `extract/lines.csv`: for each of the four lanes the row of the pencil lines, in pixels from the upper edge of the picture. `x_px` is the middle of the lane, chosen by eye.
- `extract/spots.csv`: for each of the nine spots the row of its middle. The program takes the ground around the spot away and computes the middle of the darkness. It does this three times: with all pixels that are darker than 30, 50 and 70 percent of the darkest place.

A retention factor is (start − spot) / (start − front), with the two lines of the same lane.

`fetch.py --measure` does the measurement again from the picture and compares.

## Uncertainty

- The three cuts of one spot differ by up to 4 pixels, which is 0.004 in the retention factor.
- The pencil lines are not straight. The front lies at row 392 in lane S and at row 352 in the third lane.
- The camera did not look at the plate from straight above, and nobody has corrected the picture for it. The page of the file gives no scale and does not name the substances.
- A program has measured the picture. No person has done it yet.
