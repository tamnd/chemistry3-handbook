/* F1, chapter 5: the heat of one mole of ice from 20 K to 270 K between two sums of strips; see figure.yaml. The colours are
   those of the chapter (figs/F1/_f1_05.py), mixed with the ink of the page. */
chbFigure("ice-strips", (function () {
  var W = 400, H = 236, CURVE = "#4C7391", LOW = "#0F6868", GAP = "#B3471B";
  var X0 = 40, X1 = 318, Y0 = 198, Y1 = 26, A = 20, B = 270, TOP = 40, COL = 330;
  // J/K for one mole of ice at 20, 30, ... 270 K, from data/P2/iapws-ice-water
  var CP = [2.007, 4.155, 6.087, 7.882, 9.594, 11.24, 12.817, 14.321, 15.748, 17.103, 18.399, 19.651, 20.876, 22.09, 23.303, 24.523, 25.753, 26.997, 28.254, 29.524, 30.807, 32.099, 33.402, 34.712, 36.03, 37.354];

  function cp(t) { var i = Math.min(CP.length - 2, Math.floor((t - A) / 10)); return CP[i] + (CP[i + 1] - CP[i]) * ((t - A) / 10 - i); }
  function X(t) { return X0 + (X1 - X0) * (t - A) / (B - A); }
  function Y(h) { return Y0 - (Y0 - Y1) * h / TOP; }
  function css(kind, hex, part) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " " + part + '%, var(--paper, #ffffff))"'; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function box(x0, x1, h0, h1, look) {
    return '<rect x="' + x0.toFixed(2) + '" y="' + Y(h1).toFixed(2) + '" width="' + (x1 - x0).toFixed(2) + '" height="' + (Y(h0) - Y(h1)).toFixed(2) + '" ' + look + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.strips, w = (B - A) / n, low = 0, high = 0, i;
      for (i = 0; i < n; i++) { low += w * cp(A + i * w); high += w * cp(A + (i + 1) * w); }
      return { low: low, high: high, gap: high - low, say: n < 8 ? "few" : n < 36 ? "some" : "many" };
    },
    draw: function (v, m, t) {
      var out = [], pts = [], n = v.strips, w = (B - A) / n, wide = X(A + w) - X(A), i, a, b, u;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [10, 20, 30, 40].forEach(function (y) {
        out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y(y) + '" y2="' + Y(y) + '"/>');
        out.push(text("num", X0 - 6, Y(y) + 3.5, y, "end"));
      });
      for (i = 0; i < n; i++) {
        a = A + i * w; b = a + w;
        out.push(box(X(a), X(b), 0, cp(a), css("fill", LOW, 40)));
        out.push(box(X(a), X(b), cp(a), cp(b), css("fill", GAP, 55)));
        out.push(box(COL, COL + wide, cp(a), cp(b), css("fill", GAP, 55)));
      }
      [20, 70, 120, 170, 220, 270].forEach(function (x) { out.push(text("num", X(x), Y0 + 14, x)); });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 8) + '"/>');
      out.push(text("lab", X1, Y0 + 30, "K", "end"));
      out.push(text("lab", X0 + 6, Y1 - 6, "J/K", "start"));
      for (i = 0; i <= 125; i++) { u = A + 2 * i; pts.push(t.f2(X(u)) + "," + t.f2(Y(cp(u)))); }
      out.push('<polyline fill="none" stroke-width="1.8" ' + ink("stroke", CURVE) + ' points="' + pts.join(" ") + '"/>');
      return out.join("");
    }
  };
})());
