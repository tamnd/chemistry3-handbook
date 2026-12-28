/* M3, chapter 6: the gap of indium gallium nitride against the share of indium, a line with a bend. The strip shows what an eye can see, 400 to 700 nm.
   The still twin is figs/M3/m3-06-slide-the-mixture.py. */
chbFigure("slide-the-mixture", (function () {
  var W = 440, H = 290, X0 = 44, X1 = 418, Y0 = 236, YT = 30, TOP = 4, HC = 1239.842, GAN = 3.42, INN = 0.70, BLUE = "#1D4ED8";
  var STOPS = [[400, [90, 0, 204]], [440, [51, 26, 242]], [490, [0, 140, 204]], [530, [0, 158, 38]], [580, [204, 184, 0]], [620, [230, 97, 0]], [700, [190, 45, 0]]];
  function gap(x, b) { return (1 - x) * GAN + x * INN - b * x * (1 - x); }
  function X(x) { return X0 + (X1 - X0) * x; }
  function Y(e) { return Y0 - (Y0 - YT) * e / TOP; }
  function colour(nm) {
    var i, p, q, s;
    for (i = 1; i < STOPS.length; i++) {
      p = STOPS[i - 1]; q = STOPS[i];
      if (nm <= q[0]) { s = (nm - p[0]) / (q[0] - p[0]); return "rgb(" + p[1].map(function (c, k) { return Math.round(c + s * (q[1][k] - c)); }).join(",") + ")"; }
    }
    return "rgb(190,45,0)";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = gap(v.x, v.b), nm = HC / e;
      return { gap: e, nm: nm, sag: v.b * v.x * (1 - v.x), say: nm < 400 ? "uv" : nm < 500 ? "blue" : nm < 565 ? "green" : nm <= 700 ? "red" : "ir" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", f2 = t.f2, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, d = "", seen = m.nm >= 400 && m.nm <= 700, x, y;
      for (k = 400; k < 700; k += 5) out.push('<rect x="' + X0 + '" y="' + f2(Y(HC / k)) + '" width="' + (X1 - X0) + '" height="' + f2(Y(HC / (k + 5)) - Y(HC / k) + 0.3) + '" style="fill:' + colour(k + 2.5) + ';opacity:0.42"/>');
      for (k = 0; k <= 4; k++) out.push('<path class="tick" d="M' + (X0 - 4) + " " + f2(Y(k)) + 'h4"/><text class="num" x="' + (X0 - 8) + '" y="' + f2(Y(k) + 4) + '" text-anchor="end">' + k + "</text>");
      for (k = 0; k <= 5; k++) out.push('<path class="tick" d="M' + f2(X(k / 5)) + " " + Y0 + 'v4"/><text class="num" x="' + f2(X(k / 5)) + '" y="' + (Y0 + 17) + '" text-anchor="middle">' + t.num(k / 5, k % 5 ? 1 : 0) + "</text>");
      out.push('<path class="axis" d="M' + X0 + " " + YT + "V" + Y0 + "H" + X1 + '"/>');
      out.push('<path d="M' + X(0) + " " + f2(Y(GAN)) + "L" + X(1) + " " + f2(Y(INN)) + '" fill="none" stroke-width="1.4" stroke-dasharray="5 4" style="stroke:var(--ink, #1a1a1a)"/>');
      for (k = 0; k <= 60; k++) d += (k ? "L" : "M") + f2(X(k / 60)) + " " + f2(Y(Math.max(0, gap(k / 60, v.b))));
      out.push('<path d="' + d + '" fill="none" stroke-width="2.6" style="stroke:color-mix(in srgb, ' + BLUE + ' 82%, var(--ink, #1a1a1a))"/>');
      [[0.15, 435], [0.25, 530]].forEach(function (p) {
        out.push('<circle cx="' + f2(X(p[0])) + '" cy="' + f2(Y(HC / p[1])) + '" r="5" stroke-width="1.4" style="fill:' + colour(p[1]) + ';stroke:var(--ink, #1a1a1a)"/>');
      });
      x = X(v.x); y = Y(m.gap);
      out.push('<path d="M' + f2(x) + " " + Y0 + "V" + f2(y) + "H" + X0 + '" fill="none" stroke-width="1.2" stroke-dasharray="2 3" style="stroke:var(--ink, #1a1a1a)"/>');
      out.push('<circle cx="' + f2(x) + '" cy="' + f2(y) + '" r="8" stroke-width="2" style="fill:' + (seen ? colour(m.nm) : "var(--bg, #fff)") + ';stroke:var(--ink, #1a1a1a)"/>');
      out.push('<text class="lab" x="10" y="18">' + (vi ? "vùng cấm, eV" : "gap, eV") + '</text><text class="lab" x="' + X1 + '" y="' + (Y0 + 34) + '" text-anchor="end">' + (vi ? "phần indium" : "share of indium") + "</text>");
      out.push('<circle cx="250" cy="14" r="5" stroke-width="1.4" style="fill:' + colour(435) + ';stroke:var(--ink, #1a1a1a)"/><circle cx="264" cy="14" r="5" stroke-width="1.4" style="fill:' + colour(530) + ';stroke:var(--ink, #1a1a1a)"/><text class="lab" x="275" y="18">' + (vi ? "đèn đã được làm ra" : "lamps that were built") + "</text>");
      return out.join("");
    },
  };
})());
