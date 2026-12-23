/* P3, chapter 12: one mole of steam over carbon at 1000 K and 1 bar, as a map with two extents; see figure.yaml. */
chbFigure("two-valleys-at-once", (function () {
  var W = 420, H = 236, RT = 8.314462618, G1 = -7.685, G2 = -3.021, GIBBS = "#0F6466";
  var X0 = 46, X1 = 386, Y0 = 204, Y1 = 34, A0 = 0.7496, B0 = 0.1266, RINGS = null;
  function gas(a, b) { return [1 - a - b, a - b, b, a + b]; }   // H2O, CO, CO2, H2 in mol
  function height(a, b) {
    var s = a * G1 + b * G2, all = 1 + a;
    gas(a, b).forEach(function (n) { if (n > 0) s += RT * n * Math.log(n / all); });
    return s;
  }
  function X(a) { return X0 + (X1 - X0) * a; }
  function Y(b) { return Y0 - (Y0 - Y1) * b / 0.5; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function seg(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  // Along a ray from the lowest point the land climbs, so halving the interval finds the place of a level.
  function cut(u, w, below) {
    var lo = 0, hi = 2, m, i;
    for (i = 0; i < 30; i++) { m = (lo + hi) / 2; if (below(A0 + m * u, B0 + m * w)) lo = m; else hi = m; }
    return lo;
  }
  function rings() {
    var out = [];
    [-21.9, -21.5, -20.5, -19, -17, -14, -10, -5].forEach(function (level) {
      var now = [], k;
      function end() { if (now.length > 1) out.push(now.join(" ")); now = []; }
      for (k = 0; k <= 120; k++) {
        var u = Math.cos(Math.PI * k / 60), w = Math.sin(Math.PI * k / 60);
        var edge = cut(u, w, function (a, b) { return Math.min.apply(null, gas(a, b)) >= 0; });
        var d = cut(u, w, function (a, b) { return Math.min.apply(null, gas(a, b)) >= 0 && height(a, b) < level; });
        if (d < edge - 1e-6) now.push(X(A0 + d * u).toFixed(1) + "," + Y(B0 + d * w).toFixed(1)); else end();
      }
      end();
    });
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = Math.min(v.b, v.a - 0.005, 1 - v.a - 0.005), n = gas(v.a, b), all = 1 + v.a;
      var one = G1 + RT * Math.log(n[1] * n[3] / (n[0] * all)), two = G2 + RT * Math.log(n[2] * n[3] / (n[1] * n[0]));
      var say = Math.abs(one) < 1.5 && Math.abs(two) < 1.5 ? "both" : (one < 0 ? "on" : "back") + (two < 0 ? "on" : "back");
      return { b: b, g: height(v.a, b), one: one, two: two, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      if (!RINGS) RINGS = rings();
      out.push('<polygon fill-opacity="0.1" ' + ink("fill", GIBBS) + ' points="' + [X(0), Y(0), X(0.5), Y(0.5), X(1), Y(0)].join(" ") + '"/>');
      RINGS.forEach(function (p) { out.push('<polyline fill="none" stroke-width="1" ' + ink("stroke", GIBBS) + ' points="' + p + '"/>'); });
      out.push(seg("axis", X(0), Y(0), X(1), Y(0)), seg("axis", X(0), Y(0), X(0), Y1 - 8), seg("axis", X(0), Y(0), X(0.5), Y(0.5)), seg("axis", X(0.5), Y(0.5), X(1), Y(0)));
      [0, 0.2, 0.4, 0.6, 0.8, 1].forEach(function (x) { out.push(text("num", X(x), Y0 + 14, t.num(x, x % 1 ? 1 : 0))); });
      [0, 0.1, 0.2, 0.3, 0.4, 0.5].forEach(function (y) { out.push(text("num", X0 - 6, Y(y) + 4, t.num(y, y ? 1 : 0), "end")); });
      out.push(text("lab", X1, Y0 + 28, vi ? "tiến độ của phản ứng 1, mol" : "extent of reaction 1, mol", "end"));
      out.push(text("lab", 12, 13, vi ? "tiến độ của phản ứng 2, mol" : "extent of reaction 2, mol", "start"));
      out.push(seg("ref", X(v.a), Y(m.b), X(v.a), Y0), seg("ref", X0, Y(m.b), X(v.a), Y(m.b)));
      out.push('<circle class="dot-a" r="4.5" cx="' + t.f2(X(v.a)) + '" cy="' + t.f2(Y(m.b)) + '"/>');
      return out.join("");
    },
  };
})());
