/* P3, chapter 8: the area under (pV/(RT) - 1)/p of carbon dioxide at 320 K, and phi that follows from it. AREA has the function at 0, 5, ... 100 bar in
   1e-5 for each bar, from the volumes of data/P3/real-gases. See figure.yaml. */
chbFigure("fugacity-area", (function () {
  var W = 440, H = 330, X0 = 56, X1 = 420;
  var AREA = [-392.84, -397.12, -402.21, -407.56, -413.25, -419.31, -425.79, -432.74, -440.24, -448.36, -457.21, -466.91, -477.63, -489.61, -503.14, -518.66, -536.74, -558.15, -583.40, -610.67, -631.01];

  function sum(p) { var s = 0, k; for (k = 0; k < p / 5; k++) s += 2.5 * (AREA[k] + AREA[k + 1]) / 1e5; return s; }
  function X(p) { return X0 + (X1 - X0) * p / 100; }
  function U(a) { return 40 - 120 * a / 700; }            // the upper graph, 0 to -7 thousandths
  function D(f) { return 288 - 90 * (f - 0.5) / 0.5; }    // the lower graph, phi from 0.5 to 1
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = sum(v.p), f = Math.exp(s);
      return { area: s, phi: f, f: f * v.p, say: v.p === 0 ? "none" : v.p < 100 ? "some" : "end" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, a = [], b = [], c = [];
      function grid(y, name) { out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(y) + '" x2="' + X1 + '" y2="' + t.f2(y) + '"/>', text("num", X0 - 7, y + 3.5, name, "end")); }
      [0, 2, 4, 6].forEach(function (g) { grid(U(-100 * g), g ? "−" + g : "0"); });
      [0.6, 0.8, 1].forEach(function (g) { grid(D(g), t.num(g, 1)); });
      for (k = 0; k <= 20; k++) {
        a.push(t.f2(X(5 * k)) + "," + t.f2(U(AREA[k])));
        b.push(t.f2(X(5 * k)) + "," + t.f2(D(Math.exp(sum(5 * k)))));
        if (5 * k <= v.p) c.push(a[k]);
      }
      if (v.p > 0) out.push('<polygon stroke="none" style="fill:#1d4ed8;fill-opacity:0.3" points="' + X0 + "," + U(0) + " " + c.join(" ") + " " + t.f2(X(v.p)) + "," + U(0) + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + U(0) + '" x2="' + X1 + '" y2="' + U(0) + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + U(0) + '" x2="' + X0 + '" y2="160"/><line class="axis" x1="' + X0 + '" y1="190" x2="' + X0 + '" y2="288"/><line class="axis" x1="' + X0 + '" y1="288" x2="' + X1 + '" y2="288"/>');
      [a, b].forEach(function (q) { out.push('<polyline fill="none" style="stroke:var(--ink, #1a1a1a)" stroke-width="2.2" points="' + q.join(" ") + '"/>'); });
      out.push('<line style="stroke:#1d4ed8" stroke-width="1.4" stroke-dasharray="5 4" x1="' + t.f2(X(v.p)) + '" y1="' + U(0) + '" x2="' + t.f2(X(v.p)) + '" y2="' + t.f2(D(m.phi)) + '"/>');
      out.push('<circle style="fill:#1d4ed8" cx="' + t.f2(X(v.p)) + '" cy="' + t.f2(D(m.phi)) + '" r="5.5"/>');
      for (k = 0; k <= 4; k++) out.push('<line class="tick" x1="' + X(25 * k) + '" y1="288" x2="' + X(25 * k) + '" y2="292"/>', text("num", X(25 * k), 304, 25 * k));
      out.push(text("lab", 8, 20, '(<tspan class="it">pV</tspan>/(<tspan class="it">RT</tspan>) − 1)/<tspan class="it">p</tspan>, ' + (vi ? "0,001 cho mỗi bar" : "0.001 for each bar"), "start"));
      out.push(text("it", 12, 190, "φ", "start"), text("lab", X1, 322, vi ? "áp suất, bar" : "pressure, bar", "end"));
      return out.join("");
    },
  };
})());
