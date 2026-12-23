package equation

import (
	"fmt"
	"testing"
)

// The equations are those of any first book, and each one was counted by hand.
func TestSidesThatAgree(t *testing.T) {
	for _, c := range []struct {
		left, right []Part
		want        string
	}{
		{[]Part{{1, "CH4"}, {2, "O2"}}, []Part{{1, "CO2"}, {2, "H2O"}}, "map[C:1 H:4 O:4]"},
		{[]Part{{1, "Fe2O3"}, {3, "CO"}}, []Part{{2, "Fe"}, {3, "CO2"}}, "map[C:3 Fe:2 O:6]"},
		{[]Part{{6, "CO2"}, {6, "H2O"}}, []Part{{1, "C6H12O6"}, {6, "O2"}}, "map[C:6 H:12 O:18]"},
	} {
		left, err1 := Atoms(c.left)
		right, err2 := Atoms(c.right)
		if err1 != nil || err2 != nil || fmt.Sprint(left) != c.want || fmt.Sprint(right) != c.want {
			t.Errorf("%v gives %v and %v gives %v, want %s", c.left, left, c.right, right, c.want)
		}
	}
}

func TestSidesThatDiffer(t *testing.T) {
	left, _ := Atoms([]Part{{1, "Fe2O3"}, {2, "CO"}})
	right, _ := Atoms([]Part{{2, "Fe"}, {3, "CO2"}})
	if fmt.Sprint(left) != "map[C:2 Fe:2 O:5]" || fmt.Sprint(right) != "map[C:3 Fe:2 O:6]" {
		t.Errorf("got %v and %v", left, right)
	}
}

func TestBadFormula(t *testing.T) {
	if atoms, err := Atoms([]Part{{1, "CO2"}, {2, "Water"}}); err == nil || atoms != nil {
		t.Errorf("got %v and the error %v, want no atoms and an error", atoms, err)
	}
}
