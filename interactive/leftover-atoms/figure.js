/* F1, chapter 3: ammonia on hot platinum with the four numbers that the reader chooses. For each element the atoms that go in
   and those that come out stand in two rows, and what has no partner is marked. The atoms are counted from the formulas; see
   figure.yaml. The still twin is figs/F1/f1-03-leftover-atoms.py. */
chbFigure("leftover-atoms", (function () {
  var W = 420, H = 262, X0 = 92, STEP = 11.6, FIT = "#0F6868", OVER = "#B3471B";
  // atoms in NH3, O2, NO, H2O
  var ROWS = [["N", 1, 0, 1, 0], ["H", 3, 0, 0, 2], ["O", 0, 2, 1, 1]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function count(v) {
    return ROWS.map(function (r) { return [r[1] * v.a + r[2] * v.b, r[3] * v.c + r[4] * v.d]; });
  }
  function gcd(a, b) { return b ? gcd(b, a % b) : a; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = count(v).map(function (p) { return p[1] - p[0]; });
      var fit = e.filter(function (x) { return x === 0; }).length;
      return { n: e[0], h: e[1], o: e[2], fit: fit,
        say: fit < 3 ? (fit === 2 ? "two" : "far") : gcd(gcd(v.a, v.b), gcd(v.c, v.d)) === 1 ? "done" : "twice" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      out.push('<text x="210" y="24" text-anchor="middle" font-size="15" fill="currentColor">' + v.a + " NH₃ + " + v.b + " O₂ → " + v.c + " NO + " + v.d + " H₂O</text>");
      count(v).forEach(function (p, i) {
        var y = 58 + 70 * i, both = Math.min(p[0], p[1]);
        out.push('<text x="16" y="' + (y + 16) + '" font-size="17" text-anchor="middle" fill="currentColor">' + ROWS[i][0] + "</text>");
        [0, 1].forEach(function (side) {
          var yy = y + 24 * side, k, x;
          out.push(text("lab", X0 - 14, yy + 4, (side ? (vi ? "ra " : "out ") : (vi ? "vào " : "in ")) + p[side], "end"));
          for (k = 0; k < p[side]; k++) {
            x = X0 + STEP * k;
            if (k < both) out.push("<circle " + ink("fill", FIT) + ' cx="' + x.toFixed(1) + '" cy="' + yy + '" r="4.3"/>');
            else out.push('<circle fill="none" stroke-width="2.2" ' + ink("stroke", OVER) + ' cx="' + x.toFixed(1) + '" cy="' + yy + '" r="4"/>');
          }
        });
      });
      return out.join("");
    },
  };
})());
