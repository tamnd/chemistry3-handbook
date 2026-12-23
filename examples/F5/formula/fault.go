package formula

import "fmt"

// longest is how many digits a number in a formula may have.
const longest = 6

// fault goes through the formula once and gives the first fault as an error.
// A place counts from 1, as a person counts.
func fault(signs []rune) error {
	if len(signs) == 0 {
		return fmt.Errorf("the formula is empty; write one like H2O")
	}
	opened := []int{} // the places of the brackets that are still open
	empty := true     // nothing was read yet in this group or bracket
	i := 0
	for i < len(signs) {
		var err error
		switch {
		case isCapital(signs[i]):
			i, err = faultInSymbol(signs, i)
			empty = false
		case signs[i] == '(':
			opened = append(opened, i+1)
			i = i + 1
			empty = true
		case signs[i] == ')':
			err = faultAtClose(i+1, opened, empty)
			if err == nil {
				opened = opened[:len(opened)-1]
				i, err = faultInNumber(signs, i+1)
			}
		case isDot(signs[i]) && !empty && len(opened) == 0:
			i, err = faultInNumber(signs, i+1)
			empty = true
		default:
			err = faultInSign(signs, i)
		}
		if err != nil {
			return err
		}
	}
	return faultAtEnd(len(signs), opened, empty)
}

// region symbol
// faultInSymbol looks at the symbol at place i and at the number behind it.
func faultInSymbol(signs []rune, i int) (int, error) {
	name, next := symbol(signs, i)
	if !isElement(name) {
		return i, fmt.Errorf("position %d: found %q, which is no element%s",
			i+1, name, hint(signs, i))
	}
	return faultInNumber(signs, next)
}

// endregion

// faultInNumber looks at the number that may begin at place i and gives the place after it.
func faultInNumber(signs []rune, i int) (int, error) {
	_, next := number(signs, i)
	if next > i && signs[i] == '0' {
		return i, fmt.Errorf("position %d: found a number that begins with 0; a count begins with 1 to 9", i+1)
	}
	if next-i > longest {
		return i, fmt.Errorf("position %d: found a number with %d digits; at most %d are read", i+1, next-i, longest)
	}
	return next, nil
}

// region close
// faultAtClose looks at a closing bracket. Opened has the places of the open ones.
func faultAtClose(place int, opened []int, empty bool) error {
	if len(opened) == 0 {
		return fmt.Errorf("position %d: found %q, but no bracket is open", place, ")")
	}
	if empty {
		return fmt.Errorf("position %d: found %q, but nothing stands in this bracket", place, ")")
	}
	return nil
}

// endregion

// faultAtEnd looks for what is missing when the formula is over.
func faultAtEnd(last int, opened []int, empty bool) error {
	if len(opened) > 0 {
		return fmt.Errorf("position %d: this bracket is never closed", opened[len(opened)-1])
	}
	if empty {
		return fmt.Errorf("position %d: the formula ends here, but a group of atoms must follow the dot", last)
	}
	return nil
}

// faultInSign names a sign that cannot stand at place i.
func faultInSign(signs []rune, i int) error {
	r := signs[i]
	what := "a formula has capitals, small letters, digits, ( ) and the dot ·"
	switch {
	case isSmall(r):
		what = "a symbol begins with a capital" + hint(signs, i)
	case isDigit(r):
		what = "a number stands behind a symbol, behind a bracket or behind the dot"
	case isDot(r):
		what = "a dot stands between two groups, and each bracket is closed before it"
	case '₀' <= r && r <= '₉':
		what = fmt.Sprintf("write the small figure as a plain %d", r-'₀')
	case r == '.' || r == '•' || r == '∙' || r == '⋅' || r == '‧':
		what = "this looks like the dot of a hydrate and is another sign; write · or *"
	case r == '[' || r == '{':
		what = "only round brackets are read"
	case r == '+' || r == '-' || r == '⁺' || r == '⁻':
		what = "charges are not read"
	}
	return fmt.Errorf("position %d: found %q; %s", i+1, string(r), what)
}

// hint looks for one letter that is too large or too small and gives "; did you mean ...?" or nothing.
func hint(signs []rune, i int) string {
	better := append([]rune{}, signs...) // a copy, so that the input stays as it is
	r := signs[i]
	switch {
	case isSmall(r): // na: try Na
		better[i] = r - 'a' + 'A'
	case i+1 < len(signs) && isSmall(signs[i+1]): // Oh: try OH
		better[i+1] = signs[i+1] - 'a' + 'A'
	case i > 0 && isCapital(signs[i-1]): // CL: try Cl
		better[i] = r - 'A' + 'a'
		i = i - 1
	}
	first, next := symbol(better, i)
	if string(better) == string(signs) || !isElement(first) {
		return ""
	}
	if next < len(better) && isCapital(better[next]) {
		if second, _ := symbol(better, next); !isElement(second) {
			return ""
		}
	}
	return fmt.Sprintf("; did you mean %q?", string(better))
}
