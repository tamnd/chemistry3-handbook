package plot

import "math"

// region lightness
// Lightness says how light a colour of a screen looks, from 0 for black to
// 100 for white. Red, green and blue go from 0 to 255.
func Lightness(red, green, blue float64) float64 {
	light := 0.2126*linear(red) + 0.7152*linear(green) + 0.0722*linear(blue)
	if light < 0.008856 {
		return 903.3 * light
	}
	return 116*math.Cbrt(light) - 16
}

// linear gives the share of the full light that a number from 0 to 255 stands for.
func linear(number float64) float64 {
	v := number / 255
	if v <= 0.04045 {
		return v / 12.92
	}
	return math.Pow((v+0.055)/1.055, 2.4)
}

// endregion
