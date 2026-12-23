package plot

import (
	"errors"
	"fmt"
	"io"
)

// region plot
// Plot is a set of points, the words at its axes, and the window through
// which you see them.
type Plot struct {
	X, Y           []float64
	XWords, YWords string  // the quantity and its unit
	Left, Right    float64 // the window along x
	Bottom, Top    float64 // the window along y
}

// endregion

// The picture is 480 pixels wide and 370 high. The window of the plot goes from 60 to 460 along x and from 320 up to 20 along y.
const (
	head  = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 370" font-family="sans-serif" font-size="14">` + "\n"
	paper = `<rect width="480" height="370" fill="white"/>` + "\n"
	frame = `<path d="M60 20V320H460" fill="none" stroke="black"/>` + "\n"
	below = `<path d="M%.1f 320v6" stroke="black"/><text x="%.1f" y="342" text-anchor="middle">%.*f</text>` + "\n"
	side  = `<path d="M60 %.1fh-6" stroke="black"/><text x="50" y="%.1f" text-anchor="end">%.*f</text>` + "\n"
	names = `<text x="260" y="364" text-anchor="middle">%s</text>` + "\n" + `<text x="60" y="14">%s</text>` + "\n"
	point = `<circle cx="%.1f" cy="%.1f" r="4"/>` + "\n"
)

// region write
// Write sends the plot to w, as a text that a browser shows as a picture.
func Write(w io.Writer, p Plot) error {
	if err := p.fault(); err != nil {
		return err
	}
	x := Scale(p.Left, p.Right, 60, 460)
	y := Scale(p.Bottom, p.Top, 320, 20)
	text := head + paper + frame
	xticks, yticks := Ticks(p.Left, p.Right, 8), Ticks(p.Bottom, p.Top, 8)
	for _, v := range xticks {
		text = text + fmt.Sprintf(below, x(v), x(v), decimals(xticks), v)
	}
	for _, v := range yticks {
		text = text + fmt.Sprintf(side, y(v), y(v)+5, decimals(yticks), v)
	}
	text = text + fmt.Sprintf(names, safe(p.XWords), safe(p.YWords))
	for i := range p.X {
		text = text + fmt.Sprintf(point, x(p.X[i]), y(p.Y[i]))
	}
	_, err := fmt.Fprintf(w, "%s</svg>\n", text)
	return err
}

// endregion

// region fault
// fault says what is missing or wrong, before anything is drawn.
func (p Plot) fault() error {
	if len(p.X) != len(p.Y) {
		return fmt.Errorf("%d numbers for x and %d for y: each point needs both", len(p.X), len(p.Y))
	}
	if p.XWords == "" || p.YWords == "" {
		return errors.New("an axis has no words: name the quantity and its unit")
	}
	if !(p.Left < p.Right) || !(p.Bottom < p.Top) {
		return errors.New("the window is empty: Left must be less than Right, Bottom less than Top")
	}
	for i, x := range p.X {
		y := p.Y[i]
		if !(p.Left <= x && x <= p.Right && p.Bottom <= y && y <= p.Top) {
			return fmt.Errorf("point %d, x = %v and y = %v, lies outside the window", i+1, x, y)
		}
	}
	return nil
}

// endregion

// safe writes the three signs that have a meaning of their own in the language of the picture in another way.
func safe(words string) string {
	out := ""
	for _, r := range words {
		switch r {
		case '<':
			out = out + "&lt;"
		case '>':
			out = out + "&gt;"
		case '&':
			out = out + "&amp;"
		default:
			out = out + string(r)
		}
	}
	return out
}
