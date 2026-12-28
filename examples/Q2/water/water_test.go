package water

import (
	"math"
	"testing"
)

const folder = "../../../data/Q2/water-ladder/extract"

func molecule(t *testing.T) *Molecule {
	t.Helper()
	m, err := Read(folder)
	if err != nil {
		t.Fatal(err)
	}
	return m
}

// The rounds and the levels were computed with PySCF 2.15.1 (data/Q2/water-ladder), without a trick that makes the rounds fewer.
func TestSettle(t *testing.T) {
	m := molecule(t)
	want, err := rows(folder+"/rounds.csv", 2)
	if err != nil {
		t.Fatal(err)
	}
	energies, f, err := m.Settle(1e-10, 100)
	if err != nil {
		t.Fatal(err)
	}
	if len(energies) != len(want)+1 {
		t.Fatalf("%d rounds, want %d", len(energies)-1, len(want))
	}
	for i, w := range want {
		if math.Abs(energies[i+1]-w[1]) > 2e-9 {
			t.Errorf("round %d: %.10f, want %.10f", i+1, energies[i+1], w[1])
		}
	}
	levels, orbitals := Levels(f, m.Overlap)
	known, err := rows(folder+"/levels.csv", 3)
	if err != nil {
		t.Fatal(err)
	}
	for i, e := range levels {
		if math.Abs(e-known[i][2]) > 2e-5 {
			t.Errorf("level %d: %.6f, want %.6f", i+1, e, known[i][2])
		}
	}
	// The cloud has ten electrons
	n := 0.0
	for a, line := range Cloud(orbitals, m.Pairs) {
		for b, p := range line {
			n += p * m.Overlap[a][b]
		}
	}
	if math.Abs(n-10) > 1e-9 {
		t.Errorf("%.6f electrons, want 10", n)
	}
}

func TestNotAtRest(t *testing.T) {
	energies, _, err := molecule(t).Settle(1e-10, 3)
	if err == nil || err.Error() != "not at rest after 3 rounds" || len(energies) != 4 {
		t.Errorf("got %v and %d rounds", err, len(energies))
	}
}

func TestPushIsKeptOnce(t *testing.T) {
	m := molecule(t)
	if len(m.push) != 406 {
		t.Errorf("%d pushes, want 406", len(m.push))
	}
	if m.Push(1, 0, 3, 3) != m.Push(3, 3, 0, 1) {
		t.Error("the order inside a pair, or of the pairs, changes a push")
	}
}

func TestReadNothing(t *testing.T) {
	if _, err := Read("no-such-folder"); err == nil {
		t.Error("no error for a folder that is not there")
	}
}
