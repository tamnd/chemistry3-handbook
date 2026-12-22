/* F1, chapter 4: the pH of 25.0 mL of ethanoic acid (0.0966 mol/L, pKa 4.76) against the volume of sodium hydroxide
   (0.100 mol/L), with the tangent at one volume. The pH comes from the charge balance, the slope from its derivative; see
   figure.yaml. The colours are those of the chapter (figs/F1/_f1_04.py), mixed with the ink of the page. */
chbFigure("titration-tangent", (function () {
  var W = 400, H = 226, CURVE = "#4C7391", V0 = 25, C = 0.0966, B = 0.1, KA = Math.pow(10, -4.76), KW = 1e-14;
  var X0 = 40, X1 = 372, Y0 = 188, Y1 = 22, END = 35, TOP = 14, EQ = 24.15;

  function pH(v) {
    var lo = -2, hi = 16, i, m, h;
    for (i = 0; i < 80; i++) {
      m = (lo + hi) / 2;
      h = Math.pow(10, -m);
      if (h - KW / h + (B * v - C * V0 * KA / (KA + h)) / (V0 + v) > 0) lo = m; else hi = m;
    }
    return (lo + hi) / 2;
  }
  function slope(v) {
    var h = Math.pow(10, -pH(v)), w = V0 + v, part = KA / (KA + h);
    var byH = 1 + KW / (h * h) + C * V0 / w * KA / ((KA + h) * (KA + h));
    var byV = (B * V0 + C * V0 * part) / (w * w);
    return byV / byH / (h * Math.LN10);
  }
  function X(v) { return X0 + (X1 - X0) * v / END; }
  function Y(q) { return Y0 - (Y0 - Y1) * q / TOP; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function seg(c, a, b, d, e) {
    return '<line class="' + c + '" x1="' + X(a).toFixed(2) + '" y1="' + Y(b).toFixed(2) + '" x2="' + X(d).toFixed(2) + '" y2="' + Y(e).toFixed(2) + '"/>';
  }
  var curve = [];
  (function () {
    var i, v;
    for (i = 0; i <= 350; i++) { v = i / 10; curve.push([v, pH(v)]); }
    for (i = 1; i < 40; i++) { v = EQ - 0.1 + i / 200; curve.push([v, pH(v)]); }
    curve.sort(function (a, b) { return a[0] - b[0]; });
  })();

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = slope(v.volume);
      return { pH: pH(v.volume), slope: s,
        say: Math.abs(v.volume - EQ) < 0.35 ? "leap" : v.volume < 5 ? "start" : v.volume < 19 ? "buffer" : v.volume < EQ ? "near" : "after" };
    },
    draw: function (v, m, t) {
      var out = [], dx, dy, k, kx = (X1 - X0) / END, ky = (Y0 - Y1) / TOP;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, 2, 4, 6, 8, 10, 12].forEach(function (y) {
        if (y) out.push(seg("grid", 0, y, END, y));
        out.push(text("num", X0 - 6, Y(y) + 3.5, y, "end"));
      });
      [0, 5, 10, 15, 20, 25, 30, 35].forEach(function (x) {
        out.push(seg("grid", x, 0, x, TOP));
        out.push(text("num", X(x), Y0 + 14, x));
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 8) + '"/>');
      out.push(text("lab", X0 + 8, Y1 - 6, "pH", "start"));
      out.push(text("lab", X1 + 8, Y0 + 30, '<tspan class="it">V</tspan> (mL)', "end"));
      out.push('<polyline fill="none" stroke-width="1.6" ' + ink("stroke", CURVE) + ' points="' +
        curve.map(function (p) { return t.f2(X(p[0])) + "," + t.f2(Y(p[1])); }).join(" ") + '"/>');
      // the tangent, 46 units long to each side in the picture
      k = 46 / Math.sqrt(kx * kx + m.slope * ky * m.slope * ky);
      dx = k;
      dy = k * m.slope;
      out.push(seg("path", v.volume - dx, m.pH - dy, v.volume + dx, m.pH + dy));
      out.push('<circle class="dot-a" r="3.6" cx="' + t.f2(X(v.volume)) + '" cy="' + t.f2(Y(m.pH)) + '"/>');
      return out.join("");
    }
  };
})());
