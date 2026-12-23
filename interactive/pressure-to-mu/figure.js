/* P3, chapter 7: the chemical potential of an ideal gas against its pressure and against the logarithm; see figure.yaml.
   The colours are those of figs/P3/_p3_07.py, mixed with the ink of the page. */
chbFigure("pressure-to-mu", (function () {
  var W = 440, H = 226, R = 8.314462618, GIBBS = "#0F6868", LO = -20, HI = 11;
  var L = { x0: 40, x1: 196, a: 0, b: 12 }, S = { x0: 262, x1: 418, a: -2.2, b: 1.2 }, Y0 = 184, Y1 = 28;

  function rt(T) { return R * (T + 273.15) / 1000; }
  function X(g, v) { return g.x0 + (g.x1 - g.x0) * (v - g.a) / (g.b - g.a); }
  function Y(m) { return Y0 - (Y0 - Y1) * (m - LO) / (HI - LO); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function seg(c, a, b, d, e) { return '<line class="' + c + '" x1="' + a.toFixed(1) + '" y1="' + b.toFixed(1) + '" x2="' + d.toFixed(1) + '" y2="' + e.toFixed(1) + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ten = rt(v.T) * Math.LN10;
      return { p: Math.pow(10, v.s), mu: ten * v.s + 0, ten: ten, say: Math.abs(v.s) < 0.01 ? "start" : v.s < 0 ? "low" : "high" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], pts = [], i, p, k = rt(v.T);
      [L, S].forEach(function (g) {
        [-20, -15, -10, -5, 0, 5, 10].forEach(function (y) {
          out.push(seg("grid", g.x0, Y(y), g.x1, Y(y)), text("num", g.x0 - 5, Y(y) + 3.5, t.num(y, 0), "end"));
        });
        (g === L ? [0, 2, 4, 6, 8, 10, 12] : [-2, -1, 0, 1]).forEach(function (x) { out.push(text("num", X(g, x), Y0 + 14, t.num(x, 0))); });
        out.push(seg("axis", g.x0, Y0, g.x1 + 6, Y0), seg("axis", g.x0, Y0, g.x0, Y1 - 8));
        out.push(text("lab", g.x0 + 6, Y1 - 8, '<tspan class="it">μ</tspan> \u2212 <tspan class="it">μ</tspan>° (kJ/mol)', "start"));
      });
      out.push(text("lab", L.x1 + 6, Y0 + 30, '<tspan class="it">p</tspan> (bar)', "end"));
      out.push(text("lab", S.x1 + 6, Y0 + 30, 'log(<tspan class="it">p</tspan>/<tspan class="it">p</tspan>°)', "end"));
      for (i = 0; i <= 200; i++) {
        p = 12 * Math.pow(Math.exp(LO / k) / 12, i / 200);           // from 12 bar down to the foot of the picture
        pts.push(t.f2(X(L, p)) + "," + t.f2(Y(k * Math.log(p))));
      }
      out.push('<polyline fill="none" stroke-width="1.8" ' + ink("stroke", GIBBS) + ' points="' + pts.join(" ") + '"/>');
      var a = Math.max(S.a, LO / m.ten);
      out.push('<line stroke-width="1.8" ' + ink("stroke", GIBBS) + ' x1="' + t.f2(X(S, a)) + '" y1="' + t.f2(Y(a * m.ten)) + '" x2="' + t.f2(X(S, S.b)) + '" y2="' + t.f2(Y(S.b * m.ten)) + '"/>');
      [[L, m.p], [S, v.s]].forEach(function (r) {
        out.push(seg("ref", X(r[0], r[1]), Y0, X(r[0], r[1]), Y(m.mu)), seg("ref", r[0].x0, Y(m.mu), X(r[0], r[1]), Y(m.mu)));
        out.push('<circle class="dot-a" r="4" cx="' + t.f2(X(r[0], r[1])) + '" cy="' + t.f2(Y(m.mu)) + '"/>');
      });
      return out.join("");
    },
  };
})());
