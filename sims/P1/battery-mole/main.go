// Command battery-mole does the battery lab of P1, Chapter 2, in numbers: it fills a tube with hydrogen, reads the meter,
// the clock and the scale with errors, and computes the Avogadro constant as the reader does. README.md says what it models.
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
		fmt.Fprintln(os.Stderr, "battery-mole:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("battery-mole", flag.ContinueOnError)
	fs.SetOutput(w)
	current := fs.Float64("current", 60, "mean current, mA; at most 100")
	fall := fs.Float64("fall", 0.08, "part of the current that is lost during a run")
	time := fs.Float64("time", 600, "length of a run, s")
	temp := fs.Float64("temp", 25, "temperature of the water and the gas, °C")
	pressure := fs.Float64("pressure", 100, "pressure of the air, kPa")
	meter := fs.Float64("meter", 2, "standard error of the scale of the meter, percent")
	digit := fs.Float64("digit", 0.3, "scatter of one reading of the current, mA")
	clock := fs.Float64("clock", 2, "standard error of the time, s")
	volume := fs.Float64("volume", 0.1, "standard error of the volume, mL")
	kelvin := fs.Float64("kelvin", 2, "standard error of the temperature, K")
	kpa := fs.Float64("kpa", 1, "standard error of the pressure, kPa")
	water := fs.Float64("water", 25, "water round the pencil that takes up hydrogen, mL")
	solubility := fs.Float64("solubility", 0.00078, "hydrogen that one litre of water can hold at 1 bar, mol")
	slow := fs.Float64("slow", 300, "time in which the room for hydrogen in the water falls to 1/e, s")
	wait := fs.Float64("wait", 300, "time that the current runs before the tube goes over the pencil, s")
	tables := fs.Int("tables", 10000, "number of virtual kitchens")
	seed := fs.Uint64("seed", 2, "seed of the random numbers")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	r := Run{Current: *current / 1000, Fall: *fall, Time: *time, T: *temp + 273.15, P: *pressure}
	e := Errors{Meter: *meter / 100, Digit: *digit / 1000, Time: *clock, V: *volume, T: *kelvin, P: *kpa}
	switch {
	case *dir == "":
		return fmt.Errorf("give the output folder with -out")
	case !(*current > 0 && *current <= 100 && *time > 0 && *time <= 1500 && *fall >= 0 && *fall < 1):
		return fmt.Errorf("want 0 < current <= 100 mA, 0 < time <= 1500 s and 0 <= fall < 1")
	case !(*temp >= 0 && *temp <= 29.8 && *pressure > 50 && *pressure < 110):
		return fmt.Errorf("want water from 0 to 29.8 °C, where the line of the vapour holds, and air from 50 to 110 kPa")
	case !(e.Meter >= 0 && e.Digit >= 0 && e.Time >= 0 && e.V >= 0 && e.T >= 0 && e.P >= 0):
		return fmt.Errorf("want no negative error")
	case !(*water >= 0 && *solubility >= 0 && *slow > 0 && *wait >= 0 && *tables >= 100 && *tables <= 1e7):
		return fmt.Errorf("want no negative water, solubility or wait, slow above zero, and 100 tables or more")
	}
	full := r.Volume(r.Moles(r.Time))
	if full > 5 {
		return fmt.Errorf("this run makes %.2f mL, and the lab stops at 5 mL", full)
	}
	d, err := out.New(*dir, fmt.Sprintf("simulated by: go run ./P1/battery-mole -current %g -fall %g -time %g -temp %g -pressure %g -meter %g -digit %g -clock %g -volume %g -kelvin %g -kpa %g -water %g -solubility %g -slow %g -wait %g -tables %d -seed %d -out DIR",
		*current, *fall, *time, *temp, *pressure, *meter, *digit, *clock, *volume, *kelvin, *kpa, *water, *solubility, *slow, *wait, *tables, *seed))
	if err != nil {
		return err
	}

	// The gas in the tube, with no loss, after the wait, and with no wait.
	round25 := Water{Full: *solubility * *water / 1000, Time: *slow}
	inTube := func(t, wait float64) float64 {
		return math.Max(0, r.Volume(r.Moles(t)-round25.Taken(wait+t)+round25.Taken(wait)))
	}
	var fill [][]float64
	for i := 0; i <= 40; i++ {
		t := r.Time * float64(i) / 40
		fill = append(fill, []float64{round(t, 3), round(r.Volume(r.Moles(t)), 4), round(inTube(t, *wait), 4), round(inTube(t, 0), 4)})
	}
	if err := d.CSV("fill.csv", []string{"t_s", "V_no_loss_mL", "V_after_wait_mL", "V_no_wait_mL"}, fill, 6); err != nil {
		return err
	}

	// One log of the current.
	var log [][]float64
	charge := 0.0
	for i, x := range r.Log(Errors{Digit: e.Digit}, stat.Rand(*seed, 0)) {
		x = round(1000*x, 1)
		log = append(log, []float64{round(r.Time*(float64(i)+0.5)/Readings, 3), x})
		charge += x / 1000 * r.Time / Readings
	}
	if err := d.CSV("current.csv", []string{"t_s", "simulated_reading_mA"}, log, 6); err != nil {
		return err
	}

	// Many kitchens: a careful reader, one who forgets the vapour, and one who does not wait.
	noWait := 1 - inTube(r.Time, 0)/full
	afterWait := 1 - inTube(r.Time, *wait)/full
	const low, width, bars = 4.8, 0.04, 60
	var careful, forgot, hasty, waited stat.Sample
	count := [3][bars]int{}
	put := func(k int, s *stat.Sample, x float64) {
		s.Add(x)
		if b := int(math.Floor((x/1e23 - low) / width)); b >= 0 && b < bars {
			count[k][b]++
		}
	}
	for i := range *tables {
		x := r.Read(e, 0, stat.Rand(*seed, uint64(i)+1))
		put(0, &careful, x.Result(false))
		put(1, &forgot, x.Result(true))
		put(2, &hasty, r.Read(e, noWait, stat.Rand(*seed, uint64(i)+1)).Result(false))
		waited.Add(r.Read(e, afterWait, stat.Rand(*seed, uint64(i)+1)).Result(false))
	}
	var hist [][]float64
	for b := range bars {
		hist = append(hist, []float64{round(low+width*float64(b), 2), float64(count[0][b]), float64(count[1][b]), float64(count[2][b])})
	}
	if err := d.CSV("tables.csv", []string{"NA_from_1e23", "careful", "forgot_the_vapour", "no_wait"}, hist, 6); err != nil {
		return err
	}

	// Ten kitchens for a reader with no meter: other currents, times and weather, and readings as a person writes them.
	var ten [][]float64
	for i := range 10 {
		random := stat.Rand(*seed+1, uint64(i))
		k := Run{Current: 0.001 * (50 + 30*random.Float64()), Fall: *fall, T: 273.15 + 18 + 8*random.Float64(), P: 97 + 5*random.Float64()}
		k.Time = 30 * math.Floor(20*math.Min(1, 4.8/k.volumeAfter(600)))
		x := k.Read(e, 0, random)
		x.Current, x.Time, x.V = round(1000*x.Current, 1)/1000, round(x.Time, 0), round(x.V, 1)
		x.T, x.P = round(x.T-273.15, 0)+273.15, round(x.P, 1)
		ten = append(ten, []float64{float64(i + 1), round(1000*x.Current, 1), x.Time, x.V, round(x.T-273.15, 0), x.P, round(x.Result(false)/1e23, 3)})
	}
	if err := d.CSV("ten.csv", []string{"kitchen", "mean_current_mA", "t_s", "V_mL", "T_C", "p_kPa", "NA_1e23"}, ten, 6); err != nil {
		return err
	}

	v, c, t, k, p, all := r.Budget(e)
	exact := r.Read(Errors{}, 0, stat.Rand(*seed, 0))
	percent := func(x float64) float64 { return round(100*x, 3) }
	fmt.Fprintf(w, "no error: %.8e; %.3f mL over water\n", exact.Result(false), full)
	fmt.Fprintf(w, "budget, percent: volume %.2f, current %.2f, time %.2f, temperature %.2f, pressure %.2f, all %.2f\n", 100*v, 100*c, 100*t, 100*k, 100*p, 100*all)
	fmt.Fprintf(w, "%d kitchens: mean %.4fe23, spread %.2f percent\n", *tables, careful.Mean()/1e23, 100*careful.SD()/careful.Mean())
	return d.JSON("summary.json", map[string]any{
		"note": "simulated: no person has done this lab yet", "tables": *tables,
		"exact":          map[string]float64{"NA_1e23": round(exact.Result(false)/1e23, 8), "charge_C": round(r.Current*r.Time, 6), "moles_H2": round(1e3*r.Moles(r.Time), 6) / 1e3, "V_mL": round(full, 4), "V_dry_mL": round(1000*r.Moles(r.Time)*Molar, 4)},
		"log":            map[string]float64{"charge_C": round(charge, 4)},
		"budget_percent": map[string]float64{"volume": percent(v), "current": percent(c), "time": percent(t), "temperature": percent(k), "pressure": percent(p), "all": percent(all)},
		"careful":        kitchens(&careful),
		"forgot_vapour":  kitchens(&forgot),
		"no_wait":        kitchens(&hasty),
		"after_wait":     kitchens(&waited),
		"lost_percent":   map[string]float64{"no_wait": percent(noWait), "after_wait": percent(afterWait)},
	})
}

func (r Run) volumeAfter(t float64) float64 { r.Time = t; return r.Volume(r.Moles(t)) }

func kitchens(s *stat.Sample) map[string]float64 {
	return map[string]float64{"mean_1e23": round(s.Mean()/1e23, 4), "spread_percent": round(100*s.SD()/s.Mean(), 3), "off_percent": round(100*(s.Mean()/NA-1), 3)}
}

// round keeps some decimals, so that the files are the same on every machine.
func round(x float64, decimals int) float64 {
	p := math.Pow10(decimals)
	return math.Round(x*p)/p + 0
}
