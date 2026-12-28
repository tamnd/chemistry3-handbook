package doubt

import (
	"math"
	"testing"
)

// The ten errors of the example in the chapter, in kJ/mol.
var ten = []float64{2.6, 1.5, 4.4, 0.4, 0.5, 6.7, 6.7, 1.2, -2.9, -3.4}

func TestFour(t *testing.T) {
	me, mae, rms, worst := Four(ten)
	for _, c := range []struct{ got, want float64 }{{me, 1.77}, {mae, 3.03}, {rms, 3.7413}, {worst, 6.7}} {
		if math.Abs(c.got-c.want) > 0.0005 {
			t.Errorf("found %.4f, wanted %.4f", c.got, c.want)
		}
	}
	if !(math.Abs(me) <= mae && mae <= rms && rms <= worst) {
		t.Error("the four numbers stand in the wrong order")
	}
}

func TestAgainIsTheSameTwice(t *testing.T) {
	low, high := Again(ten, 2014, 1000)
	if math.Abs(low-1.76) > 0.005 || math.Abs(high-4.46) > 0.005 {
		t.Errorf("found %.3f to %.3f", low, high)
	}
}

func TestLeave(t *testing.T) {
	if n := Leave(ten, 2.306); n != 10 {
		t.Errorf("the range held %d of 10", n)
	}
	if n := Leave([]float64{0, 0.1, -0.1, 0.05, 9}, 3.182); n != 4 {
		t.Errorf("the range held %d of 5, but the 9 stands far out", n)
	}
}
