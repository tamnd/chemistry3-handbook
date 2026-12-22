// Command rust-drop follows a drop of salt water on iron: oxygen, electrons, ions and rust (docs/plan/volumes/P2.md, Chapter 12).
// README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"

	"github.com/tamnd/chemistry3-handbook/sims/P2/rust-drop/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "rust-drop:", err)
		os.Exit(1)
	}
}

const (
	ironMass = 55.845 // g/mol
	rustMass = 89.859 // g/mol, Fe(OH)2
	density  = 7.87   // g/cm3, iron
)

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("rust-drop", flag.ContinueOnError)
	fs.SetOutput(w)
	radius := fs.Float64("radius", 4, "the radius of the drop, mm")
	height := fs.Float64("height", 1.66, "the height in the middle, mm")
	shape := fs.String("shape", "drop", "drop, or gap for a flat layer below a tight cover, with air at the edge only")
	long := fs.Bool("long", false, "a long drop in place of a round one; totals are then for one metre")
	oxygen := fs.Float64("oxygen", 0.28, "the oxygen in water that is at rest with the air, mmol/L")
	diffusion := fs.Float64("d", 2.0e-9, "the diffusion constant of oxygen, m2/s")
	rate := fs.Float64("rate", 5.9e-4, "the rate at which the metal uses oxygen, at the standard potential of the iron, m/s")
	salt := fs.Float64("salt", 0.1, "salt (NaCl) in the water, mol/L")
	film := fs.Float64("film", 0.01, "the part of the iron current that is left where the water is basic; 1 for no film")
	hours := fs.Float64("hours", 6, "how long the drop lies there")
	rings := fs.Int("rings", 80, "steps of the grid from the middle to the rim")
	layers := fs.Int("layers", 16, "steps of the grid from the metal to the surface")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	shapes := map[string]model.Shape{"drop": model.Cap, "gap": model.Gap}
	form, ok := shapes[*shape]
	if !ok {
		return fmt.Errorf("the shape %q is not drop or gap", *shape)
	}
	if !(*hours > 0) || math.IsInf(*hours, 0) {
		return fmt.Errorf("want a time above 0")
	}
	if *dir == "" {
		return fmt.Errorf("give the output folder with -out")
	}
	d := model.Drop{Shape: form, Long: *long, Radius: *radius / 1000, Height: *height / 1000, Oxygen: *oxygen, D: *diffusion, Rate: *rate,
		Salt: *salt * 1000, Film: *film, Rings: *rings, Layers: *layers}
	s, err := d.Start()
	if err != nil {
		return err
	}
	o, err := out.New(*dir, fmt.Sprintf("go run ./P2/rust-drop -radius %g -height %g -shape %s -long=%t -oxygen %g -d %g -rate %g -salt %g -film %g -hours %g -rings %d -layers %d -out DIR",
		*radius, *height, *shape, *long, *oxygen, *diffusion, *rate, *salt, *film, *hours, *rings, *layers))
	if err != nil {
		return err
	}
	last := len(s.R) - 1
	metal := s.Total(ones(last + 1))
	ring := func() (place float64) {
		most := -1.0
		for i, x := range s.Rust {
			if x > most {
				most, place = x, s.R[i]*1000
			}
		}
		return place
	}

	// The steps grow with the time, because everything is fast at the start.
	const steps, marks = 120, 6
	rows := [][]float64{}
	fmt.Fprintln(w, "   time   current,   iron from the    change from iron ions   most rust,")
	fmt.Fprintln(w, "      h       A/m2   inner half, %    to OH- ions, mm         mm")
	for k := 1; k <= steps; k++ {
		if err := s.Step(*hours*3600*math.Pow(float64(k)/steps, 3) - s.Time); err != nil {
			return err
		}
		border, there := s.Border()
		if !there {
			border = d.Radius
			if s.Excess[0] >= 0 {
				border = 0
			}
		}
		inner := 100 * s.Inside(s.Give, d.Radius/2)
		rows = append(rows, []float64{round(s.Time/3600, 6), round(s.Total(s.Take)/metal, 5), round(inner, 3), round(border*1000, 3), round(ring(), 3),
			round(s.Total(s.Gone)/metal*ironMass/density, 6)})
		if k%(steps/marks) == 0 {
			fmt.Fprintf(w, "%7.3f %10.3f %15.0f %19.2f %15.2f\n", s.Time/3600, s.Total(s.Take)/metal, inner, border*1000, ring())
		}
	}
	if err := o.CSV("time.csv", []string{"t_h", "current_a_m2", "inner_half_percent", "border_mm", "most_rust_mm", "iron_gone_mean_um"}, rows, 9); err != nil {
		return err
	}

	// Along the metal at the end. OH- and iron ions are never in the same place.
	rows = nil
	for i, r := range s.R {
		rows = append(rows, []float64{round(r*1000, 5), round(s.H[i]*1000, 5), round(s.Oxygen[i*(d.Layers+1)], 5), round(s.Take[i], 4), round(s.Give[i], 4),
			round(1000*(s.Volt[i]-s.Volt[0]), 3), round(max(0, -s.Excess[i])/2, 4), round(max(0, s.Excess[i]), 4),
			round(s.Gone[i]*ironMass/density, 4), round(s.Rust[i]*rustMass/10, 4)})
	}
	if err := o.CSV("metal.csv", []string{"r_mm", "height_mm", "oxygen", "taken_a_m2", "given_a_m2", "voltage_mv", "iron_mmol_l", "hydroxide_mmol_l", "iron_gone_um", "rust_mg_cm2"}, rows, 9); err != nil {
		return err
	}

	// The oxygen in the drop, as a part of that at the surface.
	rows = nil
	for i, r := range s.R {
		for j := range d.Layers + 1 {
			rows = append(rows, []float64{round(r*1000, 4), round(s.H[i]*1000*float64(j)/float64(d.Layers), 4), round(s.Oxygen[i*(d.Layers+1)+j], 4)})
		}
	}
	if err := o.CSV("oxygen.csv", []string{"r_mm", "z_mm", "oxygen"}, rows, 9); err != nil {
		return err
	}
	fmt.Fprintf(w, "after %g h the middle has lost %.2f um of iron, the place at 0.9 of the radius %.2f um; %.0f%% of the lost iron comes from the inner half\n",
		*hours, s.Gone[0]*ironMass/density, at(s.R, s.Gone, 0.9*d.Radius)*ironMass/density, 100*s.Inside(s.Gone, d.Radius/2))
	border, _ := s.Border()
	return o.JSON("summary.json", map[string]any{"radius_mm": *radius, "height_mm": *height, "shape": *shape, "long": *long, "oxygen_mmol_l": *oxygen, "d_m2_s": *diffusion,
		"rate_m_s": *rate, "salt_mol_l": *salt, "film": *film, "hours": *hours, "conductivity_s_m": round(d.Conductivity(), 4),
		"current_a_m2": round(s.Total(s.Take)/metal, 5), "iron_gone_inner_half_percent": round(100*s.Inside(s.Gone, d.Radius/2), 2),
		"iron_gone_middle_um": round(s.Gone[0]*ironMass/density, 4), "border_mm": round(border*1000, 3), "most_rust_mm": round(ring(), 3)})
}

// at reads a value between two places.
func at(r, q []float64, x float64) float64 {
	for i := 1; i < len(r); i++ {
		if x <= r[i] {
			return q[i-1] + (q[i]-q[i-1])*(x-r[i-1])/(r[i]-r[i-1])
		}
	}
	return q[len(q)-1]
}

func ones(n int) []float64 {
	x := make([]float64, n)
	for i := range x {
		x[i] = 1
	}
	return x
}

// round keeps some decimals, so that the files are the same on every machine.
func round(x float64, decimals int) float64 {
	p := math.Pow10(decimals)
	return math.Round(x*p)/p + 0
}
