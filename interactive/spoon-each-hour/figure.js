/* E1, chapter 12: the level of colour in a bucket with one spoon after each pause; see figure.yaml. The colours are those of the
   chapter (figs/E1/_e1_12.py), mixed with the ink of the page. */
chbFigure("spoon-each-hour", (function () {
  var W = 400, H = 236, CURVE = "#9F1239", X0 = 40, X1 = 372, Y0 = 194, Y1 = 26, END = 24;

  function X(t) { return X0 + (X1 - X0) * t / END; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var stays = Math.pow(2, -v.pause / v.half), top = 1 / (1 - stays);
      return { top: top, low: top * stays, gone: 100 * (1 - stays), say: stays < 0.1 ? "empty" : top > 3 ? "full" : "middle" };
    },
    draw: function (v, m, t) {
      var out = [], d = [], n = Math.round(END / v.pause), high = Math.max(2, Math.ceil(1.1 * m.top)), step = high > 5 ? 2 : 1, level = 0, i, j, u, y;
      function Y(a) { return Y0 - (Y0 - Y1) * a / high; }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (y = 0; y <= high; y += step) {
        if (y) out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(Y(y)) + '" x2="' + X1 + '" y2="' + t.f2(Y(y)) + '"/>');
        out.push(text("num", X0 - 6, Y(y) + 3.5, y, "end"));
      }
      [0, 4, 8, 12, 16, 20, 24].forEach(function (x) { out.push(text("num", X(x), Y0 + 14, x)); });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 8) + '"/>');
      out.push(text("lab", X1 + 8, Y0 + 30, "h", "end"));
      out.push('<line class="path" stroke-dasharray="4 3" x1="' + X0 + '" y1="' + t.f2(Y(m.top)) + '" x2="' + X1 + '" y2="' + t.f2(Y(m.top)) + '"/>');
      d.push("M" + X0 + " " + Y0);
      for (i = 0; i < n; i++) {
        level += 1;
        d.push("L" + t.f2(X(i * v.pause)) + " " + t.f2(Y(level)));
        for (j = 1; j <= 16; j++) { u = v.pause * j / 16; d.push("L" + t.f2(X(i * v.pause + u)) + " " + t.f2(Y(level * Math.pow(2, -u / v.half)))); }
        level *= Math.pow(2, -v.pause / v.half);
      }
      out.push('<path fill="none" stroke-width="1.4" stroke-linejoin="bevel" ' + ink("stroke", CURVE) + ' d="' + d.join(" ") + '"/>');
      return out.join("");
    }
  };
})());
