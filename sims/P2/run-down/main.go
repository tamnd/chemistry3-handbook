// Command run-down lets a cell of two metals run through a resistor until it is flat (P2, Chapter 11). README.md says
// what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"

	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "run-down:", err)
		os.Exit(1)
	}
}

// fine is the part of the shortest time constant that one step takes.
const fine = 0.02

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("run-down", flag.ContinueOnError)
	fs.SetOutput(w)
	left := fs.String("left", "Zn", "the metal that gives electrons: Mg, Al, Zn, Fe, Pb, Cu or Ag")
	right := fs.String("right", "Cu", "the metal whose ion takes them")
	cl := fs.Float64("cl", 1, "the ion on the left at the start, mol/L")
	cr := fs.Float64("cr", 1, "the ion on the right at the start, mol/L")
	vl := fs.Float64("vl", 50, "the volume on the left, mL")
	vr := fs.Float64("vr", 50, "the volume on the right, mL")
	r := fs.Float64("r", 110, "all the resistance of the circuit, ohm")
	temp := fs.Float64("t", 25, "temperature, °C")
	cut := fs.Float64("cut", 0.9, "a voltage in V; the program says when the cell falls below it")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *dir == "" {
		return fmt.Errorf("give the output folder with -out")
	}
	a, ok := halves[*left]
	b, ok2 := halves[*right]
	if !ok || !ok2 {
		return fmt.Errorf("the metals are Mg, Al, Zn, Fe, Pb, Cu and Ag")
	}
	c := cell{Left: a, Right: b, CL: *cl, CR: *cr, VL: *vl / 1000, VR: *vr / 1000, R: *r, T: *temp + 273.15}

	most := float64(b.Z) * faraday * c.VR * c.CR // C, when all of the ion on the right is gone
	var rows [][]float64
	var last, before, at moment
	seen := math.Inf(1)
	last.S.Charge = math.Inf(-1)
	keep := func(m moment) {
		e := c.voltage(m.S)
		rows = append(rows, []float64{m.T / 3600, m.S.Charge, e, 1000 * e / c.R, m.S.Left, math.Exp(m.S.LnR), c.lnQ(m.S) / math.Ln10})
		last, seen = m, e
	}
	last3, err := c.run(fine, func(m moment) {
		e := c.voltage(m.S)
		if m.T > 0 && c.voltage(before.S) >= *cut && e < *cut {
			at = m
		}
		before = m
		// a row for each 200th of the charge and for each 10 mV
		if m.S.Charge-last.S.Charge > most/200 || seen-e > 0.01 {
			keep(m)
		}
	})
	if err != nil {
		return err
	}
	keep(last3)

	d, err := out.New(*dir, fmt.Sprintf("simulated by: go run ./P2/run-down -left %s -right %s -cl %g -cr %g -vl %g -vr %g -r %g -t %g -cut %g -out DIR",
		*left, *right, *cl, *cr, *vl, *vr, *r, *temp, *cut))
	if err != nil {
		return err
	}
	if err := d.CSV("curve.csv", []string{"t_h", "charge_C", "voltage_V", "current_mA", "left_M", "right_M", "log_Q"}, rows, 6); err != nil {
		return err
	}
	z, _, _ := c.electrons()
	first := rows[0]
	fmt.Fprintf(w, "%s | %s ion %g M || %s ion %g M | %s, z = %d, E° = %.4f V, log K = %.2f\n", a.Name, a.Name, c.CL, b.Name, c.CR, b.Name, z, c.standard(), c.lnK()/math.Ln10)
	fmt.Fprintf(w, "start: %.4f V, %.2f mA; flat after %.1f h and %.0f C, %.4g of all the ions on the right\n", first[2], first[3], last3.T/3600, last3.S.Charge, last3.S.Charge/most)
	sum := map[string]any{
		"note": "simulated: no cell was built", "z": z, "E_standard_V": digits(c.standard(), 6), "log_K": digits(c.lnK()/math.Ln10, 6),
		"start_V": digits(first[2], 6), "flat_after_h": digits(last3.T/3600, 6), "charge_C": digits(last3.S.Charge, 6),
		"end_left_M": digits(last3.S.Left, 6), "end_right_M": digits(math.Exp(last3.S.LnR), 5), "end_log_Q": digits(c.lnQ(last3.S)/math.Ln10, 6),
	}
	if at.T > 0 {
		fmt.Fprintf(w, "under %g V after %.1f h and %.6f of the charge, with %.2g mol/L on the right\n", *cut, at.T/3600, at.S.Charge/last3.S.Charge, math.Exp(at.S.LnR))
		sum["cut_V"], sum["cut_after_h"], sum["cut_right_M"] = *cut, digits(at.T/3600, 6), digits(math.Exp(at.S.LnR), 2)
	}
	return d.JSON("summary.json", sum)
}

// digits rounds to n significant digits, so that the files are the same on every machine.
func digits(x float64, n int) float64 {
	if x == 0 {
		return 0
	}
	p := math.Pow10(n - 1 - int(math.Floor(math.Log10(math.Abs(x)))))
	return math.Round(x*p) / p
}
