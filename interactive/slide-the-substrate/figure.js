/* B1, chapter 8: one enzyme during 24 acts of time. It waits 1/s and then works for one act, where s is the substrate in multiples of K_M. See figure.yaml. */
chbFigure("slide-the-substrate", (function () {
  var W = 440, H = 304, TIME = 24, X0 = 14, X1 = 426, BAR = 26, GX = 50, FOOT = 262, TOP = 160, HIGH = 10;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 80%, var(--ink, #1a1a1a))"; }
  function law(s) { return s / (1 + s); }
  function U(t) { return X0 + (X1 - X0) * t / TIME; }
  function X(s) { return GX + (X1 - GX) * s / HIGH; }
  function Y(q) { return FOOT - (FOOT - TOP) * q; }
  // the strip of one enzyme at the substrate s: waiting is empty, working is dark
  function strip(t, s, y, hex) {
    var out = ['<rect class="bg" x="' + X0 + '" y="' + y + '" width="' + (X1 - X0) + '" height="' + BAR + '"/>'], turn = 1 + 1 / s, i, a, b;
    for (i = 0; i * turn + 1 / s < TIME - 1e-9; i++) {
      a = i * turn + 1 / s; b = Math.min(a + 1, TIME);
      out.push('<rect x="' + t.f2(U(a)) + '" y="' + y + '" width="' + t.f2(Math.max(U(b) - U(a) - 0.8, 0.1)) + '" height="' + BAR + '" style="' + ink("fill", hex) + '"/>');
    }
    out.push('<rect x="' + X0 + '" y="' + y + '" width="' + (X1 - X0) + '" height="' + BAR + '" style="fill:none;stroke:var(--ink, #1a1a1a);stroke-width:0.8"/>');
    return out.join("");
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = law(v.s);
      return { full: 100 * q, acts: TIME * q, wait: 1 / v.s, say: v.s < 0.5 ? "low" : v.s <= 2 ? "half" : "high" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, p = [], s, KM = 'K<tspan dy="3" font-size="8">M</tspan><tspan dy="-3"> </tspan>';
      out.push('<text class="lab" x="' + X0 + '" y="18">' + (vi ? "với lượng cơ chất của bạn" : "with your amount of substrate") + "</text>" + strip(t, v.s, 24, "#0F6868"));
      out.push('<text class="lab" x="' + X0 + '" y="72">' + (vi ? "để so sánh: cơ chất bằng " : "to compare: substrate at ") + KM + "</text>" + strip(t, 1, 78, "#9CA3AF"));
      out.push('<text class="lab" text-anchor="end" x="' + X1 + '" y="120">' + (vi ? "thời gian →" : "time →") + "</text>");
      for (i = 0; i <= 2; i++) out.push('<line class="grid" x1="' + GX + '" x2="' + X1 + '" y1="' + Y(i / 2) + '" y2="' + Y(i / 2) + '"/><text class="num" text-anchor="end" x="' + (GX - 6) + '" y="' + (Y(i / 2) + 4) + '">' + 50 * i + "</text>");
      for (i = 0; i <= HIGH; i += 2) out.push('<text class="num" text-anchor="middle" x="' + t.f2(X(i)) + '" y="' + (FOOT + 16) + '">' + i + "</text>");
      out.push('<text class="lab" x="8" y="' + (TOP - 12) + '">' + (vi ? "tốc độ, % của mức cao nhất" : "rate, % of the highest") + "</text>");
      out.push('<text class="lab" text-anchor="end" x="' + X1 + '" y="' + (FOOT + 34) + '">' + (vi ? "cơ chất, tính theo số lần " : "substrate, in multiples of ") + KM + "</text>");
      for (i = 0; i <= 200; i++) { s = HIGH * Math.pow(i / 200, 1.6); p.push(X(s).toFixed(1) + "," + Y(law(s)).toFixed(1)); }
      out.push('<polyline points="' + p.join(" ") + '" style="fill:none;stroke-width:2.6;' + ink("stroke", "#0F6868") + '"/>');
      out.push('<line class="ref" x1="' + t.f2(X(v.s)) + '" x2="' + t.f2(X(v.s)) + '" y1="' + FOOT + '" y2="' + t.f2(Y(law(v.s))) + '"/>');
      out.push('<circle cx="' + t.f2(X(v.s)) + '" cy="' + t.f2(Y(law(v.s))) + '" r="6" style="stroke:var(--ink, #1a1a1a);stroke-width:1.2;' + ink("fill", "#0F6868") + '"/>');
      return out.join("");
    }
  };
})());
