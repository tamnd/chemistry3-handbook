/* E1, chapter 12: the share of charged molecules of a weak acid against the pH; see figure.yaml. On the right a hundred molecules stand
   for all of them: full with a minus for the charged ones, empty rings for the others. */
chbFigure("charged-at-this-ph", (function () {
  var W = 400, H = 216, CURVE = "#9F1239", X0 = 38, X1 = 216, Y0 = 174, Y1 = 26, GX = 252, GY = 34, D = 14;

  function X(p) { return X0 + (X1 - X0) * (p - 1) / 8; }
  function Y(s) { return Y0 - (Y0 - Y1) * s / 100; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function share(p, h) { return 100 / (1 + Math.pow(10, h - p)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = share(v.ph, v.half);
      return { charged: s, free: 10 * (100 - s), say: s < 5 ? "low" : s > 95 ? "high" : "half" };
    },
    draw: function (v, m, t) {
      var out = [], pts = [], i, p, x, y, n = Math.round(m.charged);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, 50, 100].forEach(function (s) {
        if (s) out.push('<line class="grid" x1="' + X0 + '" y1="' + Y(s) + '" x2="' + X1 + '" y2="' + Y(s) + '"/>');
        out.push(text("num", X0 - 6, Y(s) + 3.5, s, "end"));
      });
      for (i = 1; i <= 9; i++) out.push(text("num", X(i), Y0 + 14, i));
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 8) + '"/>');
      out.push(text("lab", X1 + 8, Y0 + 30, "pH", "end"));
      out.push(text("lab", X0 + 6, Y1 - 8, "%", "start"));
      for (i = 0; i <= 160; i++) { p = 1 + 8 * i / 160; pts.push(t.f2(X(p)) + "," + t.f2(Y(share(p, v.half)))); }
      out.push('<polyline fill="none" stroke-width="2" ' + ink("stroke", CURVE) + ' points="' + pts.join(" ") + '"/>');
      out.push('<circle r="4" ' + ink("fill", CURVE) + ' cx="' + t.f2(X(v.ph)) + '" cy="' + t.f2(Y(m.charged)) + '"/>');
      for (i = 0; i < 100; i++) {
        x = GX + D * (i % 10); y = GY + D * Math.floor(i / 10);
        if (i < n) {
          out.push('<circle r="5" ' + ink("fill", CURVE) + ' cx="' + x + '" cy="' + y + '"/>');
          out.push('<line stroke="#ffffff" stroke-width="1.4" x1="' + (x - 2.6) + '" y1="' + y + '" x2="' + (x + 2.6) + '" y2="' + y + '"/>');
        } else {
          out.push('<circle r="4.4" fill="none" stroke-width="1.2" ' + ink("stroke", CURVE) + ' cx="' + x + '" cy="' + y + '"/>');
        }
      }
      return out.join("");
    }
  };
})());
