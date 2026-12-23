/* I1, chapter 2: the ladder of a salt of an alkali metal, to scale. The elements stand at zero. See figure.yaml. */
chbFigure("salt-ladder-chooser", (function () {
  var W = 440, H = 280, UP = "#0284C7", DOWN = "#B45309", MARK = "#0F6868";
  var METAL = ["Li", "Na", "K", "Rb", "Cs"], ATOMS = [[159.37, 685.79], [107.32, 609.36], [89.24, 514.25], [80.88, 490.11], [76.07, 457.97]];
  var HALIDE = ["F", "Cl"], HALF = [[78.99, -255.37], [121.68, -233.09]], HEAT = [[-615.97, -408.61], [-573.65, -411.15], [-567.27, -436.75], [-557.7, -435.35], [-553.54, -443.04]];
  var ZERO = 150, K = 0.158;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, at, cls) { return '<text class="' + (cls || "lab") + '" text-anchor="' + (at || "start") + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '">' + s + "</text>"; }
  function Y(e) { return ZERO - K * e; }
  function rung(a, b, e) { return '<line x1="' + a + '" y1="' + Y(e).toFixed(1) + '" x2="' + b + '" y2="' + Y(e).toFixed(1) + '" style="stroke:var(--ink, #1a1a1a);stroke-width:2"/>'; }
  function step(x, a, b, hex, wide) {
    var y = Y(a), z = Y(b), s = z < y ? 1 : -1, tip = Math.min(8, Math.abs(z - y) * 0.6);
    return '<line x1="' + x + '" y1="' + y.toFixed(1) + '" x2="' + x + '" y2="' + (z + s * tip).toFixed(1) + '" style="stroke-width:' + wide + ";" + ink("stroke", hex) + '"/>' +
      '<polygon points="' + x + "," + z.toFixed(1) + " " + (x - 4.5) + "," + (z + s * tip).toFixed(1) + " " + (x + 4.5) + "," + (z + s * tip).toFixed(1) + '" style="stroke:none;' + ink("fill", hex) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ions = ATOMS[v.metal][1] + HALF[v.halide][1], heat = HEAT[v.metal][v.halide];
      return { ions: ions, heat: heat, lat: ions - heat, say: v.halide ? "chloride" : "fluoride" };
    },
    draw: function (v, m, t) {
      var a = ATOMS[v.metal], b = HALF[v.halide], M = METAL[v.metal], X = HALIDE[v.halide], e = 0, x = 62, d = 62;
      function n(q) { return (q > 0 ? "+" : "−") + t.num(Math.abs(q), 0); }
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push('<line class="grid" x1="8" y1="' + ZERO + '" x2="' + (W - 8) + '" y2="' + ZERO + '"/>');
      out.push(rung(10, x, 0), word(10, ZERO + 17, M + "(s) + ½ " + X + "₂(g)"));
      [a[0], b[0], a[1] - a[0], b[1] - b[0]].forEach(function (q, i) {
        var last = i === 3;
        out.push(step(x, e, e + q, last ? DOWN : UP, 2.6));
        out.push(word(x + (last ? 8 : -6), last ? Y(e + q / 2) + 4 : Math.min(Y(e + q / 2) + 4, Y(e) - 4), n(q), last ? "start" : "end"));
        e += q;
        out.push(rung(x, x + (last ? 118 : d), e));
        if (last) out.push(word(x + 64, Y(e) - 7, M + "⁺(g) + " + X + "⁻(g)"));
        x += d;
      });
      x += 20;
      out.push(rung(x - 46, x + 40, m.heat), step(x, e, m.heat, MARK, 5));
      out.push(word(x + 10, Y(0.3 * e + 0.7 * m.heat) + 4, n(-m.lat)));
      out.push(word(x - 52, Y(m.heat) + 4, M + X + "(s)  " + n(m.heat), "end"));
      return out.join("");
    }
  };
})());
