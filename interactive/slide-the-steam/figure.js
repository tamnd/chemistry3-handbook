/* T4, chapter 9: the share of ethane that can become ethene, against the temperature, with a slider for the pressure and one for the steam. Ideal gases, heat
   capacities that follow the temperature, and ethene and hydrogen as the only products. */
chbFigure("slide-the-steam", (function () {
  var W = 440, H = 300, LEFT = 46, TOP = 38, WIDE = 370, HIGH = 206, GAS = 8.314462618;

  // The heat capacity of each gas is A + B t + C t^2 + D t^3 + E / t^2 in J/(K mol), t in 1000 K: [up to this t, A, B, C, D, E]
  // (NIST WebBook; for ethane our fit to its table).
  var WARM = {
    C2H4: [[1.2, -6.38788, 184.4019, -112.9718, 28.49593, 0.31554], [6, 106.5104, 13.7326, -2.628481, 0.174595, -26.14469]],
    H2: [[1, 33.066178, -11.363417, 11.432816, -2.772874, -0.158558], [2.5, 18.563083, 12.257357, -2.859786, 0.268238, 1.97799]],
    C2H6: [[1.5, -6.366589, 212.168091, -103.069262, 19.500175, 0.374805]]
  };
  function gained(gas, t) {                      // heat in kJ and entropy in J/K of one mole from 25 °C to t
    var u = 0.29815, h = 0, s = 0, rows = WARM[gas], i, r, v;
    for (i = 0; i < rows.length && u < t; i++) {
      r = rows[i]; v = Math.min(r[0], t);
      h += r[1] * (v - u) + r[2] * (v * v - u * u) / 2 + r[3] * (Math.pow(v, 3) - Math.pow(u, 3)) / 3 + r[4] * (Math.pow(v, 4) - Math.pow(u, 4)) / 4 - r[5] * (1 / v - 1 / u);
      s += r[1] * Math.log(v / u) + r[2] * (v - u) + r[3] * (v * v - u * u) / 2 + r[4] * (Math.pow(v, 3) - Math.pow(u, 3)) / 3 - r[5] * (1 / (v * v) - 1 / (u * u)) / 2;
      u = v;
    }
    return [h, s];
  }
  function constant(celsius) {
    var t = (celsius + 273.15) / 1000, a = gained("C2H4", t), b = gained("H2", t), c = gained("C2H6", t);
    return Math.exp(-(136.94 + a[0] + b[0] - c[0] - t * (120.64 + a[1] + b[1] - c[1])) * 1000 / (GAS * 1000 * t));
  }
  function share(celsius, bar, steam) {          // (K + P) x^2 + K n x - K (1 + n) = 0
    var k = constant(celsius), a = k + bar, b = k * steam, c = k * (1 + steam);
    return (-b + Math.sqrt(b * b + 4 * a * c)) / (2 * a);
  }
  function across(c) { return LEFT + WIDE * (c - 500) / 500; }
  function up(x) { return TOP + HIGH * (1 - x); }
  function line(kind, a, b, c, d) { return '<line class="' + kind + '" x1="' + a.toFixed(1) + '" y1="' + b.toFixed(1) + '" x2="' + c.toFixed(1) + '" y2="' + d.toFixed(1) + '"/>'; }
  function text(kind, x, y, s, side) { return '<text class="' + kind + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = share(v.t, v.p, v.n), dry = share(v.t, v.p, 0);
      return { share: 100 * x, dry: 100 * dry, gain: 100 * (x - dry), say: x < 0.3 ? "cold" : x < 0.7 ? "middle" : "hot" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, base = TOP + HIGH, d;
      for (k = 0; k <= 5; k++) {
        out.push(line("grid", across(500 + 100 * k), TOP, across(500 + 100 * k), base), text("num", across(500 + 100 * k), base + 16, t.num(500 + 100 * k, 0)));
        out.push(line("grid", LEFT, up(k / 5), LEFT + WIDE, up(k / 5)), text("num", LEFT - 6, up(k / 5) + 4, t.num(20 * k, 0), "end"));
      }
      out.push(line("axis", LEFT, TOP, LEFT, base), line("axis", LEFT, base, LEFT + WIDE, base));
      [["ref", 0], ["path", v.n]].forEach(function (c) {
        d = [];
        for (k = 0; k <= 100; k++) { d.push(across(500 + 5 * k).toFixed(1) + " " + up(share(500 + 5 * k, v.p, c[1])).toFixed(1)); }
        out.push('<path class="' + c[0] + '" fill="none" d="M' + d.join("L") + '"/>');
      });
      out.push(line("ref", across(v.t), base, across(v.t), up(m.share / 100)));
      out.push('<circle class="dot" r="4.5" cx="' + across(v.t).toFixed(1) + '" cy="' + up(m.share / 100).toFixed(1) + '"/>');
      out.push(text("lab", 12, 20, vi ? "phần ethane có thể phản ứng, %" : "share of the ethane that can react, %", "start"));
      out.push(text("lab", LEFT + WIDE / 2, base + 38, vi ? "nhiệt độ, °C (nét đứt: không có hơi nước)" : "temperature in °C (dashed: without steam)"));
      return out.join("");
    }
  };
})());
