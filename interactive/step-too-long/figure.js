/* F1, chapter 13: a decay y' = -k y followed to kt = 12 in equal steps, once along the slope at the start of each step
   (forward) and once along the slope at its end (backward). The slider sets k times the step. The colours are those of the
   chapter (figs/F1/_f1_13.py), mixed with the ink of the page. */
chbFigure("step-too-long", (function () {
  var W = 400, H = 240, PLUS = "#B3471B", ROOT = "#0F6868", T = 12, TOP = 2.4;
  var X0 = 30, X1 = 386, Y1 = 14, Y0 = 206;

  function X(t) { return X0 + (X1 - X0) * t / T; }
  function Y(y) { return Y0 - (Y0 - Y1) * (y + TOP) / (2 * TOP); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = v.product, f = 1 - x, b = 1 / (1 + x);
      return { product: x, forward: f, backward: b, truth: Math.exp(-x), n: Math.floor(T / x + 1e-9),
               say: x <= 1 ? "calm" : x < 2 ? "swing" : x === 2 ? "edge" : "burst" };
    },
    draw: function (v, m, t) {
      var out = [], r = "", i, y, z, x, path, s;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i <= T; i += 2) {
        out.push('<line class="grid" x1="' + t.f2(X(i)) + '" y1="' + Y1 + '" x2="' + t.f2(X(i)) + '" y2="' + Y0 + '"/>');
        out.push(text("num", X(i), Y0 + 14, t.num(i, 0)));
      }
      for (i = -2; i <= 2; i++) {
        out.push('<line class="' + (i ? "grid" : "axis") + '" x1="' + X0 + '" y1="' + t.f2(Y(i)) + '" x2="' + X1 + '" y2="' + t.f2(Y(i)) + '"/>');
        out.push(text("num", X0 - 6, Y(i) + 4, t.num(i, 0), "end"));
      }
      out.push(text("lab", X1 - 12, Y0 + 28, '<tspan class="it">kt</tspan>'));
      for (i = 0; i <= 200; i++) { x = T * i / 200; r += (i ? " L" : "M") + t.f2(X(x)) + " " + t.f2(Y(Math.exp(-x))); }
      out.push('<path fill="none" class="line" d="' + r + '"/>');
      [[m.backward, ROOT], [m.forward, PLUS]].forEach(function (one) {
        path = "M" + t.f2(X(0)) + " " + t.f2(Y(1)); y = 1; var dots = '<circle r="2.8" ' + ink("fill", one[1]) + ' cx="' + t.f2(X(0)) + '" cy="' + t.f2(Y(1)) + '"/>';
        for (i = 1; i <= m.n; i++) {
          z = y * one[0];
          if (Math.abs(z) > TOP) {                       // the way out of the frame is cut at its edge
            s = ((z > 0 ? TOP : -TOP) - y) / (z - y);
            path += " L" + t.f2(X((i - 1 + s) * m.product)) + " " + t.f2(Y(z > 0 ? TOP : -TOP));
            break;
          }
          path += " L" + t.f2(X(i * m.product)) + " " + t.f2(Y(z));
          dots += '<circle r="2.8" ' + ink("fill", one[1]) + ' cx="' + t.f2(X(i * m.product)) + '" cy="' + t.f2(Y(z)) + '"/>';
          y = z;
        }
        out.push('<path fill="none" stroke-width="1.6" ' + ink("stroke", one[1]) + ' d="' + path + '"/>' + dots);
      });
      return out.join("");
    }
  };
})());
