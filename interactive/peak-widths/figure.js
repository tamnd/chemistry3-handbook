/* F1, chapter 5: two peaks, one high and narrow, the other half as high with a width that can be changed; see figure.yaml. The
   colours are those of the chapter (figs/F1/_f1_05.py), mixed with the ink of the page. */
chbFigure("peak-widths", (function () {
  var W = 400, H = 220, A = "#0F6868", B = "#5B3E8C";
  var X0 = 34, X1 = 388, Y0 = 182, Y1 = 26, T = 90, TOP = 110, ROOT = Math.sqrt(2 * Math.PI);

  function X(t) { return X0 + (X1 - X0) * t / T; }
  function Y(h) { return Y0 - (Y0 - Y1) * h / TOP; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(x0, y0, x1, y1, look) {
    return "<line " + look + ' x1="' + x0.toFixed(2) + '" y1="' + y0.toFixed(2) + '" x2="' + x1.toFixed(2) + '" y2="' + y1.toFixed(2) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = 100 * 2 * ROOT, b = 50 * v.width * ROOT;
      return { a: a, b: b, ratio: v.width / 4, say: v.width < 4 ? "less" : v.width === 4 ? "same" : "more" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      [25, 50, 75, 100].forEach(function (h) {
        out.push(line(X0, Y(h), X1, Y(h), 'class="grid"'));
        out.push(text("num", X0 - 4, Y(h) + 3.5, h, "end"));
      });
      [0, 30, 60, 90].forEach(function (s) { out.push(text("num", X(s), Y0 + 14, s)); });
      [["A", 100, 2, 10, A], ["B", 50, v.width, 50, B]].forEach(function (p) {
        var top = [], i, x;
        for (i = -40; i <= 40; i++) {
          x = i / 10;
          top.push(t.f2(X(p[3] + p[2] * x)) + "," + t.f2(Y(p[1] * Math.exp(-x * x / 2))));
        }
        out.push('<polygon fill-opacity="0.3" ' + ink("fill", p[4]) + ' points="' + top.join(" ") + '"/>');
        out.push('<polyline fill="none" stroke-width="1.8" ' + ink("stroke", p[4]) + ' points="' + top.join(" ") + '"/>');
        out.push(text("lab", X(p[3]), Y(p[1]) - 6, p[0]));
      });
      out.push(line(X0, Y0, X1, Y0, 'class="axis"'));
      out.push(line(X0, Y0, X0, Y1 - 6, 'class="axis"'));
      out.push(text("lab", X1, Y0 + 30, "s", "end"));
      out.push(text("lab", X0 + 4, Y1 - 12, "mV", "start"));
      return out.join("");
    }
  };
})());
