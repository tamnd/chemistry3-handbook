// Command coffee-cup computes the temperature in a cup in which a reaction runs, and does the analysis of P2, Chapter 3
// with the simulated readings: a line through the cooling, drawn back to the time of mixing. README.md says what it models.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"

	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "coffee-cup:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("coffee-cup", flag.ContinueOnError)
	fs.SetOutput(w)
	n := fs.Float64("n", 0.0882, "extent when all has reacted, mol")
	dh := fs.Float64("dh", -94.66, "reaction enthalpy, kJ/mol")
	k := fs.Float64("k", 0.03, "rate constant of the reaction, 1/s")
	water := fs.Float64("water", 100, "mass of the liquid, g; it takes heat as water does")
	cup := fs.Float64("cup", 15, "heat capacity of the cup and the thermometer, J/K")
	loss := fs.Float64("loss", 0.15, "heat that the cup loses for each kelvin above the room, W/K")
	t0 := fs.Float64("t0", 20, "temperature at the start, °C")
	room := fs.Float64("room", 20, "temperature of the room, °C")
	end := fs.Float64("end", 360, "last reading, s")
	every := fs.Float64("every", 10, "time between two readings, s")
	from := fs.Float64("from", 180, "first reading on the line, s")
	step := fs.Float64("step", 0.5, "longest step of the method, s")
	scatter := fs.Float64("scatter", 0.1, "scatter of a reading, K")
	seed := fs.Uint64("seed", 3, "seed of the random numbers")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	switch {
	case *dir == "":
		return fmt.Errorf("give the output folder with -out")
	case !(*n > 0 && *k > 0 && *water > 0 && *cup >= 0 && *loss >= 0 && *scatter >= 0):
		return fmt.Errorf("want n, k and water above zero, and no negative cup, loss or scatter")
	case !(*step > 0 && *every >= *step && *end >= *every && *end/(*every) <= 1e5 && *end/(*step) <= 1e7):
		return fmt.Errorf("want 0 < step <= every <= end, and not too many steps")
	}
	c := Cup{N: *n, DH: *dh, K: *k, C: Water**water + *cup, Loss: *loss, T0: *t0, Room: *room}
	d, err := out.New(*dir, fmt.Sprintf("simulated by: go run ./P2/coffee-cup -n %g -dh %g -k %g -water %g -cup %g -loss %g -t0 %g -room %g -end %g -every %g -from %g -step %g -scatter %g -seed %d -out DIR",
		*n, *dh, *k, *water, *cup, *loss, *t0, *room, *end, *every, *from, *step, *scatter, *seed))
	if err != nil {
		return err
	}

	// The curve, and one set of readings with scatter, to a tenth of a degree as a kitchen thermometer shows them.
	states := c.Curve(*end, *every, *step)
	random := stat.Rand(*seed, 0)
	times, reads := make([]float64, len(states)), make([]float64, len(states))
	rows := make([][]float64, len(states))
	top := 0
	for i, s := range states {
		times[i] = round(float64(i)**every, 6)
		reads[i] = round(s.T+*scatter*random.NormFloat64(), 1)
		if math.Abs(s.T-*t0) > math.Abs(states[top].T-*t0) {
			top = i
		}
		rows[i] = []float64{times[i], round(s.Extent, 6), round(s.T, 4), round(s.Lost, 2), reads[i]}
	}
	if err := d.CSV("curve.csv", []string{"t_s", "extent_mol", "T_C", "lost_J", "simulated_reading_C"}, rows, 7); err != nil {
		return err
	}

	exact := make([]float64, len(states))
	for i, s := range states {
		exact[i] = s.T
	}
	line, err := DrawBack(times, exact, *from)
	if err != nil {
		return err
	}
	read, err := DrawBack(times, reads, *from)
	if err != nil {
		return err
	}
	highest := reads[0]
	for _, x := range reads {
		if math.Abs(x-*t0) > math.Abs(highest-*t0) {
			highest = x
		}
	}
	last := states[len(states)-1]
	full := -1000 * *dh * *n / c.C
	fmt.Fprintf(w, "no loss: a rise of %.2f K\n", full)
	fmt.Fprintf(w, "the curve: farthest from the start by %.2f K at %.0f s; the line gives %.2f K and %.1f kJ/mol\n",
		states[top].T-*t0, times[top], line.A-*t0, c.Enthalpy(line.A-*t0))
	fmt.Fprintf(w, "the readings: the highest gives %.1f kJ/mol; the line gives %.2f +- %.2f K and %.1f kJ/mol\n",
		c.Enthalpy(highest-*t0), read.A-*t0, read.ErrA, c.Enthalpy(read.A-*t0))

	// The same cup with other lids and other reactions: what the highest temperature and the line give.
	var sweep [][]float64
	for _, l := range []float64{0, 0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.6, 0.8} {
		for _, rate := range []float64{0.003, 0.01, 0.03, 0.1} {
			x := c
			x.Loss, x.K = l, rate
			peak, temps := 0.0, make([]float64, len(states))
			for i, s := range x.Curve(*end, *every, *step) {
				temps[i] = s.T
				if math.Abs(s.T-*t0) > math.Abs(peak) {
					peak = s.T - *t0
				}
			}
			b, err := DrawBack(times, temps, *from)
			if err != nil {
				return err
			}
			sweep = append(sweep, []float64{l, rate, round(peak, 3), round(c.Enthalpy(peak), 2), round(b.A-*t0, 3), round(c.Enthalpy(b.A-*t0), 2)})
		}
	}
	if err := d.CSV("sweep.csv", []string{"loss_W_per_K", "k_per_s", "peak_rise_K", "dH_from_peak_kJ_per_mol", "line_rise_K", "dH_from_line_kJ_per_mol"}, sweep, 7); err != nil {
		return err
	}
	return d.JSON("summary.json", map[string]any{
		"note":  "simulated: no cup was mixed",
		"n_mol": *n, "dH_kJ_per_mol": *dh, "k_per_s": *k, "C_J_per_K": round(c.C, 3), "C_cup_J_per_K": *cup, "loss_W_per_K": *loss,
		"rise_with_no_loss_K": round(full, 3),
		"peak":                map[string]float64{"t_s": times[top], "rise_K": round(states[top].T-*t0, 3), "dH_kJ_per_mol": round(c.Enthalpy(states[top].T-*t0), 2)},
		"line":                map[string]float64{"from_s": *from, "rise_K": round(line.A-*t0, 3), "slope_K_per_min": round(60*line.B, 4), "dH_kJ_per_mol": round(c.Enthalpy(line.A-*t0), 2)},
		"readings": map[string]float64{
			"highest_rise_K": round(highest-*t0, 1), "dH_from_highest_kJ_per_mol": round(c.Enthalpy(highest-*t0), 2),
			"line_rise_K": round(read.A-*t0, 3), "line_rise_error_K": round(read.ErrA, 3), "slope_K_per_min": round(60*read.B, 4),
			"dH_from_line_kJ_per_mol": round(c.Enthalpy(read.A-*t0), 2),
		},
		"balance_at_the_end_J": map[string]float64{
			"reaction": round(-1000**dh*last.Extent, 1), "water": round(Water**water*(last.T-*t0), 1),
			"cup": round(*cup*(last.T-*t0), 1), "room": round(last.Lost, 1),
		},
	})
}

// round keeps some decimals, so that a value near zero is the same on every machine.
func round(x float64, decimals int) float64 {
	p := math.Pow10(decimals)
	return math.Round(x*p)/p + 0
}
