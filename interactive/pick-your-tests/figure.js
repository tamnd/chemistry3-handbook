/* F5, chapter 2: nine tests against eight planted mistakes. Each slider puts one test into the set or leaves it out. The crosses are the
   answers of the programs in examples/F5/hunt. The still twin is figs/F5/f5-02-lamps.py. */
chbFigure("pick-your-tests", (function () {
  var W = 480, H = 268, GOOD = "#0F6B63", BAD = "#B91C3C";
  var TESTS = [["a", "H2O", []], ["b", "NaCl", [1]], ["c", "C12H22O11", [2]], ["d", "Ca(OH)2", [1, 3, 4]], ["e", "CH3COOH", [5]], ["f", "CuSO4·5H2O", [1, 6]],
    ["g", "Al2(SO4)3", [1, 3, 4]], ["h", "Water", [7]], ["i", "Ca(OH2", [8]]];

  function ink(c, prop) { return ' style="' + prop + ":color-mix(in srgb, " + c + ' 76%, var(--ink, #1a1a1a))"'; }
  function x(k) { return 168 + 40 * (k - 1); }
  function seen(v) {
    var s = {};
    TESTS.forEach(function (t) { if (v[t[0]]) t[2].forEach(function (k) { s[k] = 1; }); });
    return s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var tests = TESTS.filter(function (t) { return v[t[0]]; }).length, n = Object.keys(seen(v)).length;
      return { tests: tests, caught: n, say: !n ? "none" : n < 8 ? "some" : tests > 6 ? "all" : "best" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = seen(v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      for (var k = 1; k <= 8; k++) out.push('<text x="' + x(k) + '" y="18" font-size="13" font-weight="bold" text-anchor="middle" fill="currentColor">' + k + "</text>");
      out.push('<path d="M4 25H476" stroke="currentColor" stroke-width="1.2"/>');
      TESTS.forEach(function (row, r) {
        var y = 40 + 23 * r, on = v[row[0]];
        out.push('<rect x="8" y="' + (y - 6) + '" width="12" height="12" stroke="currentColor" stroke-width="1.2" fill="' + (on ? "#1D4ED8" : "none") + '"/>');
        out.push('<text x="30" y="' + (y + 5) + '" font-size="13" font-family="monospace" fill="currentColor"' + (on ? "" : ' opacity="0.6"') + ">" + row[1] + "</text>");
        for (var k = 1; k <= 8; k++) {
          var hit = row[2].indexOf(k) >= 0;
          if (hit && on) out.push('<path d="M' + (x(k) - 5) + " " + (y - 5) + "l10 10m0 -10l-10 10\" fill=\"none\" stroke-width=\"2.6\"" + ink(BAD, "stroke") + "/>");
          else out.push('<circle cx="' + x(k) + '" cy="' + y + '" r="' + (hit ? 3 : 1.2) + '" fill="currentColor" opacity="0.6"/>');
        }
      });
      out.push('<path d="M4 240H476" stroke="currentColor" stroke-width="0.8"/>');
      for (k = 1; k <= 8; k++) out.push('<text x="' + x(k) + '" y="257" font-size="11" text-anchor="middle"' + ink(s[k] ? GOOD : BAD, "fill") + ">" + (s[k] ? (vi ? "thấy" : "seen") : (vi ? "lọt" : "missed")) + "</text>");
      return out.join("");
    },
  };
})());
