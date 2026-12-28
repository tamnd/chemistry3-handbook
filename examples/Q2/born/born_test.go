package born

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, allowed float64) {
	t.Helper()
	if math.Abs(got-want) > allowed {
		t.Errorf("%s: %.4f, want %.4f", name, got, want)
	}
}

// The numbers of the examples in the chapter.
func TestChapter(t *testing.T) {
	near(t, "chloride in water", Gain(-1, 181, 78.4), -378.9, 0.05)
	near(t, "chloride at 2", Gain(-1, 181, 2), -191.9, 0.05)
	near(t, "chloride at 10", Gain(-1, 181, 10), -345.4, 0.05)
	near(t, "200 pm", Gain(1, 200, 78.4), -342.9, 0.05)
	near(t, "100 pm", Gain(1, 100, 78.4), -685.8, 0.05)
	near(t, "no liquid", Gain(1, 100, 1), 0, 1e-12)
	near(t, "double charge", Gain(2, 100, 78.4)/Gain(1, 100, 78.4), 4, 1e-12)
}

// The radius and the gain undo each other.
func TestRadius(t *testing.T) {
	for _, r := range []float64{76, 181, 300} {
		near(t, "there and back", Radius(1, Gain(1, r, 78.4), 78.4), r, 1e-9)
	}
}

// Many small portions come close to the formula: with n portions the sum is short by one part in n.
func TestParts(t *testing.T) {
	whole := -Gain(1, 181, math.Inf(1))
	near(t, "ten portions", Parts(1, 181, 1, 10)/whole, 0.9, 1e-9)
	near(t, "ten thousand portions", Parts(1, 181, 1, 10000)/whole, 0.9999, 1e-9)
	near(t, "in and out", Parts(1, 181, 78.4, 100000)-Parts(1, 181, 1, 100000), Gain(1, 181, 78.4), 0.01)
}
