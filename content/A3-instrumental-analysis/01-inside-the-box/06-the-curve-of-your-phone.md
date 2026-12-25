---
title: The curve of your phone
---

How can you test a detector of light without a better detector of light? You need a light that you know from somewhere else. In this lab it comes from a *ruler*.

Take a field of paper with black and white stripes. When half of its width is white, it sends back half as much light as white paper does. You do not have to trust any instrument for this, because you can measure the stripes. Now blur the field until no stripe can be seen. An even grey is left, and its share of light is known.

**Write down a guess.** In your picture the white field has the value 230. What will the field with half of its width white have: 115, about 140, or about 170?

:::: lab lab:ins-stripes (How much light does the number of your phone stand for?) {kind=home kit=kitchen adult=true materials="paper 2 pieces"}

::: safety {}

**Nobody has done this lab yet.** We planned it on paper and computed what should come out. If you do it, you are the first, and some step may not work as it is written.

- **Whom to call:** the emergency number and the poison centre of your country. Write both here before you start: ______ and ______.
- **Two people, and one of them is an adult.** No child under six and no animal is in the room until all things are put away.
- **The sun:** choose a window with no direct sun on it and no sun in sight. The phone and your eyes point into the room, away from the window. Nobody looks toward the sun, and the camera does not point at it.
- **The window** stays shut. Nobody climbs on anything or leans on the glass. Card and phone stand on tables or on a shelf that you reach from the floor.
- **The phone** lies on its battery, without a cable, on something firm that cannot tip. Keep the floor between phone and card free, so that nobody trips.
- **Paper burns:** no candle, no heater and no hot lamp is near the card.
- **Safety glasses:** nobody needs them here, because nothing splashes and nothing flies.
- **Afterwards:** the card goes into the waste bin for paper or into your notebook. The books and the phone go back to their places. You keep the pictures or delete them. No step asks you to send them to anybody.

:::

**You need.** A phone with a camera. The card of @fig:ins-lab-card, printed on dull white paper at 100 % size, or the page of the printed book. A second sheet of white paper. A ruler. Some books. A window with daylight. A free program that shows the mean value of a square in a picture. It takes about an hour.

::: figure fig:ins-lab-card {fig=a3-01-lab-stripes-card width=1}
The card. In each field the stripes repeat every four millimetres, and the number is the share of the width that is white.
:::

1. **Check the card with the ruler.** In the field 1/2 eight black stripes and eight white ones fill 32 millimetres. If your printer has changed the size, the shares are still right as long as all stripes got wider together. Look at the field 1/8. If the ink has run together there, leave this field out.
2. **Set up the card.** Lean it upright on books on a table, so that the light from the window falls on it from the side. All of it should look equally bright.
3. **Set up the phone.** Put it about one and a half metres away, on a pile of books, as high as the card. No zoom, no flash, no filter, no night mode.
4. **Make it blurred, on purpose.** Hold the second sheet of paper about 30 centimetres before the camera. Let the phone focus on it and hold the focus there; on many phones a long press on the screen does it. Then take the sheet away. The card must look like eight even grey fields.
5. **Take three pictures.** Then turn the card upside down and take three more.
6. **Look at a picture as large as you can.** Do you still see stripes? Then hold the focus on something nearer, 20 centimetres, and start again at step 4. Is the value of the white field 250 or more? Then make the picture darker with the slider for the exposure, and start again.
7. **Read the values.** Take a square in the *middle* of each field, less than half as wide as the field. Write down its mean value. Do it for all six pictures, and take the mean for each field.

::::

*Why must the blur happen in the light, and not in the program?* This is the heart of the lab. When the lens is out of focus, light from white and from black stripes falls on the same spot of the detector, and there the *light* is added. Only then is it bent into a value. If you take a sharp picture and let a program average it, then the *bent values* are added. For a field with half of its width white this gives about 143 and not about 173 (@fig:ins-lab-blur). The order of the boxes decides again.

::: figure fig:ins-lab-blur {fig=a3-01-lab-stripes-blurred width=1}
Stripes in sharp focus and out of focus. The mean *light* of both is the same. The values in the file are not. Computed with the rule of sRGB, for a white field with the value 230.
:::

*Why turn the card?* One side of it is nearer to the window. A field that stood on the bright side in the first three pictures stands on the dark side in the last three. In the mean most of this goes away.

## The black is not black {#sec:ins-black-not-black}

Printed ink gives back a little light, perhaps 5 percent of what white paper gives. So the field 1/8 sends you one eighth from the paper *and* a little from the seven eighths of ink. If $w$ is the white share of the width and $k$ is what the ink gives back, then the field sends the share
$$ s = w + (1 - w)\,k $$ {#eq:ins-grey-field}
of the light of the white field. The full black field is on the card for this reason: it is the blank of this lab, and it tells you $k$. For this one field we have to borrow the rule of @law:ins-share-of-light, since your own curve is not there yet. The error is small, because $k$ is small.

## Compare {#sec:ins-lab-compare}

Here is what should come out if your phone kept to the rule, the white field had 230 and the ink gave back 5 percent. **These are computed numbers. Nobody has measured them.**

| Field, white share $w$ | Share of light $s$ | Value by the rule |
| ---: | ---: | ---: |
| 0 | 0.050 | 56 |
| 1/8 | 0.169 | 102 |
| 1/4 | 0.288 | 131 |
| 3/8 | 0.406 | 154 |
| 1/2 | 0.525 | 173 |
| 5/8 | 0.644 | 189 |
| 3/4 | 0.763 | 204 |
| 1 | 1 | 230 |

Compute your own $s$ with your own $k$. Then draw your values against $s$ in @fig:ins-lab-curve, and draw a smooth line through the points.

::: figure fig:ins-lab-curve {fig=a3-01-lab-stripes-curve width=1}
Your curve goes here. The faint line is the rule of sRGB for a white field with the value 230.
:::

Do not be troubled if your curve lies beside the faint one. A phone wants to please, and many of them make the middle brighter and the dark darker. This is what the curve is for. In the following chapters you read a value, go to your curve, and take the share of light from it.

*How sure is it?* Look at the scatter of your three pictures. If the same field has 171, 174 and 172, then a value has an uncertainty of about 2, and in the middle of the scale this makes about 3 percent of the light. Now you know what your instrument is worth.

Write under the curve: **this curve is for this phone, in this mode, on this day.**

## Change one thing {#sec:ins-lab-change}

- Take the same card in the evening under a room lamp that has a white cover of its own. Do not put paper on a lamp or in front of it, because paper burns. Does the curve stay? Guess first.
- Take a sharp picture and let the program average the stripes. Which field is most wrong, and in which direction?
- Ask a friend with another phone. Do not compare your values with his. Compare the *curves*.

*Your phone does not hold the focus?* Then this lab does not work with it. Use the table in @sec:ins-phone-bends in the later chapters, and write in your report that you used the rule and not a curve of your own.
