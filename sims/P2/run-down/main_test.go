package main

import (
	"io"
	"math"
	"os"
	"path/filepath"
	"regexp"
	"strconv"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %.12g, want %.12g within %g", what, got, want, tol)
	}
}

func make2(left, right string, cl, cr, vl, vr, r float64) cell {
	return cell{Left: halves[left], Right: halves[right], CL: cl, CR: cr, VL: vl, VR: vr, R: r, T: 298.15}
}

var cells = map[string]cell{
	"zinc and copper":   make2("Zn", "Cu", 1, 1, 0.05, 0.05, 110),
	"copper and silver": make2("Cu", "Ag", 0.1, 0.5, 0.1, 0.03, 50),
	"aluminium, copper": make2("Al", "Cu", 0.01, 0.2, 0.05, 0.2, 10),
	"copper and copper": make2("Cu", "Cu", 0.01, 1, 0.05, 0.05, 100),
	"more zinc room":    make2("Zn", "Cu", 1, 0.01, 0.5, 0.05, 1000),
}

// The Gibbs energies are those of the table of the volume.
func TestTable(t *testing.T) {
	text, err := os.ReadFile("../../../thermo/nbs270.yaml")
	if err != nil {
		t.Fatal(err)
	}
	for name, h := range halves {
		ion := name + "^" + strconv.Itoa(h.Z) + "+"
		if h.Z == 1 {
			ion = name + "+"
		}
		m := regexp.MustCompile(regexp.QuoteMeta(ion) + `\(aq\): \{[^}]*dfG: (-?[0-9.]+)`).FindSubmatch(text)
		if m == nil {
			t.Errorf("no row for %s", ion)
			continue
		}
		g, _ := strconv.ParseFloat(string(m[1]), 64)
		near(t, "the Gibbs energy of "+ion, h.G, g, 0)
	}
}

// At the end the quotient is K and the voltage is zero, and the electrons in the wire are those of the atoms.
func TestEnd(t *testing.T) {
	for name, c := range cells {
		m, err := c.run(fine, func(moment) {})
		if err != nil {
			t.Fatal(name, err)
		}
		near(t, name+": the voltage at the end", c.voltage(m.S), 0, 1e-9)
		near(t, name+": ln Q at the end", c.lnQ(m.S), c.lnK(), 1e-7)
		left := float64(c.Left.Z) * faraday * c.VL * (m.S.Left - c.CL)
		right := float64(c.Right.Z) * faraday * c.VR * (c.CR - math.Exp(m.S.LnR))
		near(t, name+": charge against the metal that left", m.S.Charge/left, 1, 1e-10)
		near(t, name+": charge against the metal that came", m.S.Charge/right, 1, 1e-6)
	}
}

// Two equal metals stop when the two concentrations are equal.
func TestConcentrationCell(t *testing.T) {
	c := cells["copper and copper"]
	m, err := c.run(fine, func(moment) {})
	if err != nil {
		t.Fatal(err)
	}
	near(t, "left", m.S.Left, 0.505, 1e-6)
	near(t, "right", math.Exp(m.S.LnR), 0.505, 1e-6)
}

// The time until half the ions are gone, from an integral over the charge with the rule of Simpson, which knows nothing
// of the steps in time.
func TestTimeAgainstIntegral(t *testing.T) {
	for name, c := range cells {
		if name == "copper and copper" { // it stops before half of the ions are gone
			continue
		}
		half := float64(c.Right.Z) * faraday * c.VR * c.CR / 2
		over := func(q float64) float64 {
			s := state{q, c.CL + q/(float64(c.Left.Z)*faraday*c.VL), math.Log(c.CR - q/(float64(c.Right.Z)*faraday*c.VR))}
			return c.R / c.voltage(s)
		}
		const n = 2000
		sum := over(0) + over(half)
		for i := 1; i < n; i++ {
			w := 2.0
			if i%2 == 1 {
				w = 4
			}
			sum += w * over(half*float64(i)/n)
		}
		want := sum * half / n / 3
		var a, b moment
		if _, err := c.run(fine, func(m moment) {
			if b.S.Charge < half {
				a, b = b, m
			}
		}); err != nil {
			t.Fatal(err)
		}
		// one more step from the last moment before half, long enough to reach it
		h := (half - a.S.Charge) / c.slope(a.S).Charge
		for range 5 {
			h += (half - c.step(a.S, h).Charge) / c.slope(c.step(a.S, h)).Charge
		}
		near(t, name+": the time of half the charge", (a.T+h)/want, 1, 1e-8)
	}
}

// Half the step gives a sixteenth of the error.
func TestOrder(t *testing.T) {
	c := cells["zinc and copper"]
	at := func(h float64) float64 {
		s := state{0, c.CL, math.Log(c.CR)}
		for range int(math.Round(600000 / h)) {
			s = c.step(s, h)
		}
		return s.LnR
	}
	exact := at(500)
	ratio := (at(40000) - exact) / (at(20000) - exact)
	if ratio < 12 || ratio > 20 {
		t.Errorf("the error falls by %.1f with half the step, want about 16", ratio)
	}
}

// Twice the resistance doubles the time and changes no charge.
func TestResistor(t *testing.T) {
	a := cells["zinc and copper"]
	b := a
	b.R *= 2
	x, _ := a.run(fine, func(moment) {})
	y, _ := b.run(fine, func(moment) {})
	near(t, "time", y.T/x.T, 2, 1e-9)
	near(t, "charge", y.S.Charge/x.S.Charge, 1, 1e-12)
}

func TestOutput(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	for _, name := range []string{"curve.csv", "summary.json"} {
		got, _ := os.ReadFile(filepath.Join(dir, name))
		want, err := os.ReadFile(filepath.Join("out", name))
		if err != nil || string(got) != string(want) {
			t.Errorf("out/%s is not what the program writes now", name)
		}
	}
}

func TestFlags(t *testing.T) {
	for _, args := range [][]string{{}, {"-left", "Au", "-out", t.TempDir()}, {"-left", "Cu", "-right", "Zn", "-out", t.TempDir()}, {"-r", "0", "-out", t.TempDir()}} {
		if run(args, io.Discard) == nil {
			t.Errorf("%v: want an error", args)
		}
	}
}
