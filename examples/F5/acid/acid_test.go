package acid

import (
	"testing"

	"github.com/tamnd/chemistry3-handbook/examples/F5/near"
)

// region limits
func TestShare(t *testing.T) {
	pKa := 4.76
	cases := []struct {
		pH   float64
		want float64
	}{
		{pKa, 0.5},          // as much acid as base
		{pKa - 10, 1},       // far on the acid side
		{pKa + 1, 1.0 / 11}, // one part to ten parts
	}
	for _, c := range cases {
		got := Share(c.pH, pKa)
		if !near.Near(got, c.want, 1e-9) {
			t.Errorf("pH %.2f: got %.6f, want %.6f", c.pH, got, c.want)
		}
	}
}

// endregion

// Far on the other side the share is small, and it falls to a tenth for each unit of pH.
func TestFarOnTheBaseSide(t *testing.T) {
	if one, two := Share(14.76, 4.76), Share(15.76, 4.76); !near.Near(one/two, 10, 1e-6) || one > 1e-9 {
		t.Errorf("got %v and %v", one, two)
	}
}

// The share never grows when the pH grows, and it stays between 0 and 1.
func TestShareFalls(t *testing.T) {
	last := 1.0
	for pH := -2.0; pH <= 16; pH += 0.25 {
		got := Share(pH, 4.76)
		if got > last || got < 0 || got > 1 {
			t.Errorf("pH %.2f: got %v after %v", pH, got, last)
		}
		last = got
	}
}
