/* E1, chapter 12: the amount in the blood after one tablet of a substance with no name; see figure.yaml. The colours are those of
   the chapter (figs/E1/_e1_12.py), mixed with the ink of the page. */
chbFigure("tablet-on-its-way", (function () {
  var W = 400, H = 236, CURVE = "#9F1239", FILL = "#0F6868", X0 = 40, X1 = 372, Y0 = 194, Y1 = 26, END = 24;

  function X(t) { return X0 + (X1 - X0) * t / END; }
  function Y(m) { return Y0 - (Y0 - Y1) * m / 100; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function amount(t, q, k) {
    if (Math.abs(k - q) < 1e-6) return 100 * q * t * Math.exp(-q * t);
    return 100 * k / (k - q) * (Math.exp(-q * t) - Math.exp(-k * t));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = Math.LN2 / v.half, k = v.enter / 100;
      var when = Math.abs(k - q) < 1e-6 ? 1 / q : Math.log(k / q) / (k - q);
      return { q: q, k: k, when: when, top: amount(when, q, k), day: amount(END, q, k), say: k > 3 * q ? "fast" : k > q ? "middle" : "slow" };
    },
    draw: function (v, m, t) {
      var out = [], pts = [], i, u;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      if (m.when < END) out.push('<rect opacity="0.14" ' + ink("fill", FILL) + ' x="' + X0 + '" y="' + Y1 + '" width="' + t.f2(X(m.when) - X0) + '" height="' + (Y0 - Y1) + '"/>');
      [0, 25, 50, 75, 100].forEach(function (y) {
        if (y) out.push('<line class="grid" x1="' + X0 + '" y1="' + Y(y) + '" x2="' + X1 + '" y2="' + Y(y) + '"/>');
        out.push(text("num", X0 - 6, Y(y) + 3.5, y, "end"));
      });
      [0, 4, 8, 12, 16, 20, 24].forEach(function (x) { out.push(text("num", X(x), Y0 + 14, x)); });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 8) + '"/>');
      out.push(text("lab", X1 + 8, Y0 + 30, "h", "end"));
      out.push(text("lab", X0 + 6, Y1 - 8, "%", "start"));
      for (i = 0; i <= 240; i++) { u = END * i / 240; pts.push(t.f2(X(u)) + "," + t.f2(Y(amount(u, m.q, m.k)))); }
      out.push('<polyline fill="none" stroke-width="2" ' + ink("stroke", CURVE) + ' points="' + pts.join(" ") + '"/>');
      if (m.when < END) out.push('<circle r="3.6" ' + ink("fill", CURVE) + ' cx="' + t.f2(X(m.when)) + '" cy="' + t.f2(Y(m.top)) + '"/>');
      return out.join("");
    }
  };
})());
