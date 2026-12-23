/* I1, chapter 7: the valley of aluminium with a point that walks through it. See figure.yaml. */
chbFigure("slide-the-ph", (function () {
  var W = 440, H = 290, MARK = "#0F6868", X0 = 52, X1 = 428, TOP = 24, FOOT = 246, LOW = -10, AL = 26.9815;
  // log c at pH 0 over gibbsite, and the charge
  var SPECIES = [[8.11, 3, "Al³⁺", "#B45309"], [3.11, 2, "AlOH²⁺", "#BE123C"], [-1.99, 1, "Al(OH)₂⁺", "#7C3AED"], [-8.79, 0, "Al(OH)₃", "#15803D"], [-14.59, -1, "Al(OH)₄⁻", "#1D4ED8"]];
  var FRESH = 10.80 - 8.11;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, at, cls) { return '<text class="' + (cls || "num") + '" text-anchor="' + (at || "start") + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '">' + s + "</text>"; }
  function X(p) { return X0 + (X1 - X0) * (p - 3) / 9; }
  function Y(l) { return TOP + (FOOT - TOP) * l / LOW; }
  function each(p, solid) { return SPECIES.map(function (s) { return Math.pow(10, s[0] + (solid ? FRESH : 0) - s[1] * p); }); }
  function sum(a) { return a.reduce(function (x, y) { return x + y; }, 0); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = each(v.ph, v.solid), all = sum(c), plus = 100 * (c[0] + c[1] + c[2]) / all, base = 100 * c[4] / all, first = 100 * c[0] / all;
      return { micro: all * AL * 1e6, acid: plus, base: base, say: first >= 50 ? "left" : base >= 90 ? "right" : v.ph < 5.8 ? "slope" : "floor" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, p, l, line = [], c;
      for (i = -10; i <= 0; i += 2) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + Y(i).toFixed(1) + '" x2="' + X1 + '" y2="' + Y(i).toFixed(1) + '"/>');
        out.push('<text class="num" text-anchor="end" x="' + (X0 - 6) + '" y="' + (Y(i) + 5).toFixed(1) + '">' + (i ? '10<tspan dy="-5" font-size="9">−' + -i + "</tspan>" : "1") + "</text>");
      }
      for (i = 3; i <= 12; i++) out.push(word(X(i), FOOT + 16, String(i), "middle"));
      out.push(word(8, 13, "mol/L"), word(X1, FOOT + 33, "pH", "end"));
      SPECIES.forEach(function (s) {
        var a = null, b = null, q, h;
        for (q = 300; q <= 1200; q++) { h = s[0] + (v.solid ? FRESH : 0) - s[1] * q / 100; if (h <= 0 && h >= LOW) { a = a || [q / 100, h]; b = [q / 100, h]; } }
        if (a) out.push('<line x1="' + X(a[0]).toFixed(1) + '" y1="' + Y(a[1]).toFixed(1) + '" x2="' + X(b[0]).toFixed(1) + '" y2="' + Y(b[1]).toFixed(1) + '" style="stroke-width:1.3;stroke-dasharray:5 4;' + ink("stroke", s[3]) + '"/>');
      });
      for (p = 30; p <= 1200; p += 5) {
        if (p < 300) continue;
        l = Math.log(sum(each(p / 100, v.solid))) / Math.LN10;
        if (l <= 0) line.push(X(p / 100).toFixed(1) + "," + Y(l).toFixed(1));
      }
      out.push('<polyline points="' + line.join(" ") + '" style="fill:none;stroke-width:3;' + ink("stroke", MARK) + '"/>');
      c = each(v.ph, v.solid);
      l = Math.min(0, Math.log(sum(c)) / Math.LN10);
      out.push('<line class="grid" x1="' + X(v.ph).toFixed(1) + '" y1="' + TOP + '" x2="' + X(v.ph).toFixed(1) + '" y2="' + FOOT + '"/>');
      out.push('<circle cx="' + X(v.ph).toFixed(1) + '" cy="' + Y(l).toFixed(1) + '" r="7" style="stroke:var(--ink, #1a1a1a);stroke-width:1.2;' + ink("fill", MARK) + '"/>');
      // the species that leads
      i = c.indexOf(Math.max.apply(null, c));
      out.push('<text class="lab" text-anchor="middle" x="' + ((X0 + X1) / 2).toFixed(1) + '" y="' + (TOP + 20) + '" style="stroke:none;' + ink("fill", SPECIES[i][3]) + '">' + (t.lang === "vi" ? "nhiều nhất: " : "most of it: ") + SPECIES[i][2] + "</text>");
      return out.join("");
    }
  };
})());
