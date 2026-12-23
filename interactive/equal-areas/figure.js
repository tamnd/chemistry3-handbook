/* P3, chapter 8: a level that cuts a line of van der Waals at 0.9 of the critical temperature, and the two areas between them. See figure.yaml. */
chbFigure("equal-areas", (function () {
  var W = 440, H = 290, X0 = 50, X1 = 424, Y0 = 246, Y1 = 34, T = 0.9, LOW = 0.7186, HIGH = 1.5285;

  function P(v) { return 8 * T / (3 * v - 1) - 3 / (v * v); }
  function sum(a, b, p) { return 8 * T / 3 * Math.log((3 * b - 1) / (3 * a - 1)) + 3 / b - 3 / a - p * (b - a); }
  function cut(p, a, b) {                            // the place between a and b where the line has the pressure p
    var up = P(a) > p, m, k;
    for (k = 0; k < 80; k++) { m = (a + b) / 2; if ((P(m) > p) === up) a = m; else b = m; }
    return (a + b) / 2;
  }
  function X(v) { return X0 + (X1 - X0) * (v - 0.4) / 3.2; }
  function Y(p) { return Y0 - (Y0 - Y1) * (p - 0.38) / 0.5; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = cut(v.p, 0.45, LOW), b = cut(v.p, LOW, HIGH), c = cut(v.p, HIGH, 40), under = -sum(a, b, v.p), over = sum(b, c, v.p), d = under - over;
      return { under: under, over: over, d: d, cuts: [a, b, c], say: Math.abs(d) < 0.001 ? "same" : d < 0 ? "gas" : "liquid" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, q;
      function run(a, b, n) { var s = [], x; for (k = 0; k <= n; k++) { x = a + (b - a) * k / n; if (P(x) <= 0.88 && x <= 3.6) s.push(t.f2(X(x)) + "," + t.f2(Y(P(x)))); } return s.join(" "); }
      function part(a, b, colour) {
        var end = Math.min(b, 3.6);
        out.push('<polygon stroke="none" style="fill:' + colour + ';fill-opacity:0.35" points="' + t.f2(X(a)) + "," + t.f2(Y(v.p)) + " " + run(a, end, 120) + " " + t.f2(X(end)) + "," + t.f2(Y(v.p)) + '"/>');
      }
      for (k = 1; k <= 7; k++) out.push('<line class="tick" x1="' + X(k / 2) + '" y1="' + Y0 + '" x2="' + X(k / 2) + '" y2="' + (Y0 + 4) + '"/>', text("num", X(k / 2), Y0 + 16, t.num(k / 2, 1)));
      for (k = 4; k <= 8; k++) out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(Y(k / 10)) + '" x2="' + X1 + '" y2="' + t.f2(Y(k / 10)) + '"/>', text("num", X0 - 7, Y(k / 10) + 3.5, t.num(k / 10, 1), "end"));
      part(m.cuts[0], m.cuts[1], "#1d4ed8");
      part(m.cuts[1], m.cuts[2], "#be123c");
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y1 + '" x2="' + X0 + '" y2="' + Y0 + '"/><line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      out.push('<polyline fill="none" style="stroke:var(--ink, #1a1a1a)" stroke-width="2.2" points="' + run(0.45, 3.6, 700) + '"/>');
      out.push('<line style="stroke:var(--ink, #1a1a1a)" stroke-width="1.4" stroke-dasharray="6 4" x1="' + X0 + '" y1="' + t.f2(Y(v.p)) + '" x2="' + X1 + '" y2="' + t.f2(Y(v.p)) + '"/>');
      for (q = 0; q < 3; q++) if (m.cuts[q] <= 3.6) out.push('<circle style="fill:var(--ink, #1a1a1a)" cx="' + t.f2(X(m.cuts[q])) + '" cy="' + t.f2(Y(v.p)) + '" r="4"/>');
      out.push(text("lab", 8, 20, vi ? "áp suất, <tspan class=\"it\">p</tspan>/<tspan class=\"it\">p</tspan><tspan dy=\"4\" font-size=\"9\">c</tspan>" : "pressure, <tspan class=\"it\">p</tspan>/<tspan class=\"it\">p</tspan><tspan dy=\"4\" font-size=\"9\">c</tspan>", "start"));
      out.push(text("lab", X1, Y0 + 34, vi ? "thể tích, <tspan class=\"it\">V</tspan>/<tspan class=\"it\">V</tspan><tspan dy=\"4\" font-size=\"9\">c</tspan>" : "volume, <tspan class=\"it\">V</tspan>/<tspan class=\"it\">V</tspan><tspan dy=\"4\" font-size=\"9\">c</tspan>", "end"));
      return out.join("");
    },
  };
})());
