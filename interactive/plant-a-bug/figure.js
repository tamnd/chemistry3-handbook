/* F5, chapter 2: eight planted mistakes, one at a time, against the six chosen tests or against eleven. Which lamps are red is what the
   programs in examples/F5/cmd/02-plant found. The still twin is figs/F5/f5-02-break.py. */
chbFigure("plant-a-bug", (function () {
  var W = 480, H = 236, GOOD = "#0F6B63", BAD = "#B91C3C";
  var TESTS = ["C12H22O11", "Ca(OH)2", "CH3COOH", "CuSO4·5H2O", "Water", "Ca(OH2", "NaCl", "C8H9NO2", "Na2SO4*10H2O", "CaOH)2", ""];
  var PLANT = [["n = 10*n + digit", "n = 10*n + digit", []], ["n = 10*n + digit", "n = 9*n + digit", [0, 8]], ["r &lt;= '9'", "r &lt; '9'", [7]], ["r == '·' || r == '*'", "r == '·'", [8]],
    ["top[name] = top[name] + n", "top[name] = n", [2]], ["if len(pile) > 1", "if len(pile) > 2", [5]], ["next &lt; len(signs)", "next &lt; len(signs)-1", [6]],
    ["into[name] + n*count", "n*count", [3, 8]], ["r &lt;= 'z'", "r &lt; 'z'", []]];

  function ink(c, prop) { return ' style="' + prop + ":color-mix(in srgb, " + c + ' 76%, var(--ink, #1a1a1a))"'; }
  function red(v) { return PLANT[v.which][2].filter(function (k) { return k < (v.set ? 11 : 6); }).length; }
  function code(y, s, c) { return '<text x="118" y="' + y + '" font-size="13.5" font-family="monospace"' + (c ? ink(c, "fill") : ' fill="currentColor"') + ">" + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = red(v);
      return { tests: v.set ? 11 : 6, red: n, say: !v.which ? "right" : n ? "seen" : PLANT[v.which][2].length ? "missed" : "never" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", p = PLANT[v.which], n = v.set ? 11 : 6, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push('<text x="8" y="22" font-size="12" fill="currentColor">' + (vi ? "bản đúng" : "right") + "</text>", code(22, p[0], GOOD));
      out.push('<text x="8" y="46" font-size="12" fill="currentColor">' + (v.which ? (vi ? "bản đã sửa hỏng" : "planted") : (vi ? "không đổi gì" : "no change")) + "</text>", code(46, p[1], v.which ? BAD : GOOD));
      out.push('<path d="M4 60H476" stroke="currentColor" stroke-width="0.8"/>');
      for (var k = 0; k < n; k++) {
        var x = k < 6 ? 22 : 258, y = 84 + 26 * (k % 6), hit = p[2].indexOf(k) >= 0;
        out.push('<circle cx="' + x + '" cy="' + y + '" r="8" stroke-width="1.6" fill="' + (hit ? BAD : GOOD) + '" fill-opacity="' + (hit ? 0.75 : 0.25) + '"' + ink(hit ? BAD : GOOD, "stroke") + "/>");
        if (hit) out.push('<path d="M' + (x - 3.5) + " " + (y - 3.5) + 'l7 7m0 -7l-7 7" stroke="#fff" stroke-width="2" fill="none"/>');
        out.push('<text x="' + (x + 18) + '" y="' + (y + 5) + '" font-size="13"' + (TESTS[k] ? ' font-family="monospace"' : "") + ' fill="currentColor">' + (TESTS[k] || (vi ? "(văn bản rỗng)" : "(an empty text)")) + "</text>");
      }
      return out.join("");
    },
  };
})());
