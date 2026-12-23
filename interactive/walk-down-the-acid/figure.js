/* I1, chapter 10: the four steps from sulfur down to thin sulfuric acid, to scale. See figure.yaml. */
chbFigure("walk-down-the-acid", (function () {
  var W = 460, H = 330, TOP = 44, K = 0.385, DOWN = "#0F6868", STEPS = [-296.8, -98.9, -132.4, -95.3], NAMES = ["S", "SO₂", "SO₃", "H₂SO₄", "+ H₂O"], WIDE = 66, GAP = 22;
  var SAYS = ["top", "dioxide", "trioxide", "acid", "thin"];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, at, faint) { return '<text class="lab" text-anchor="' + (at || "middle") + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '"' + (faint ? ' opacity="0.45"' : "") + ">" + s + "</text>"; }
  function sum(n) { return STEPS.slice(0, n).reduce(function (a, b) { return a + b; }, 0); }
  function level(n) { return TOP - K * sum(n); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { step: v.step ? -STEPS[v.step - 1] : 0, sum: v.step ? -sum(v.step) : 0, say: SAYS[v.step] }; },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n, x, y, z, a;
      for (n = 0; n < 5; n++) {
        x = 12 + n * (WIDE + GAP); y = level(n);
        out.push('<line x1="' + x + '" y1="' + y.toFixed(1) + '" x2="' + (x + WIDE) + '" y2="' + y.toFixed(1) + '" style="stroke:var(--ink, #1a1a1a);stroke-width:3' + (n > v.step ? ";stroke-opacity:0.3" : "") + '"/>');
        out.push(word(x + WIDE / 2 + (n === v.step ? 11 : 0), y - 10, NAMES[n], "middle", n > v.step));
        if (n === v.step) out.push('<circle cx="' + (x + 9) + '" cy="' + (y - 11).toFixed(1) + '" r="9" fill="#E6C62F" stroke="#1a1a1a" stroke-width="1"/>');
        if (n < v.step) {
          z = level(n + 1); a = x + WIDE + GAP / 2;
          out.push('<line x1="' + a + '" y1="' + y.toFixed(1) + '" x2="' + a + '" y2="' + (z - 9).toFixed(1) + '" style="stroke-width:3.4;' + ink("stroke", DOWN) + '"/>' +
            '<polygon points="' + a + "," + z.toFixed(1) + " " + (a - 6) + "," + (z - 10).toFixed(1) + " " + (a + 6) + "," + (z - 10).toFixed(1) + '" style="stroke:none;' + ink("fill", DOWN) + '"/>');
          out.push(word(a + 10, (y + z) / 2 - (n ? 6 : 0), t.num(-STEPS[n], 1), "start"));
        }
      }
      return out.join("");
    }
  };
})());
