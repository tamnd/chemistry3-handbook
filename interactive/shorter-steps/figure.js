/* F1, chapter 13: a first-order decay with k = 0.0900 per minute, followed for 10 minutes in equal steps along the slope at
   the start of each step. The slider sets the number of steps. The colours are those of the chapter (figs/F1/_f1_13.py). */
chbFigure("shorter-steps", (function () {
  var W = 400, H = 236, PLUS = "#B3471B", K = 0.09, T = 10;
  var X0 = 34, X1 = 384, Y1 = 16, Y0 = 204, LOW = 0;

  function X(t) { return X0 + (X1 - X0) * t / T; }
  function Y(y) { return Y0 - (Y0 - Y1) * (y - LOW) / (1 - LOW); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.steps, dt = T / n, y = 1, path = [1], i, exact = Math.exp(-K * T);
      for (i = 0; i < n; i++) { y = y - K * y * dt; path.push(y); }
      return { length: dt, end: y, miss: exact - y, exact: exact, path: path, say: n === 1 ? "one" : n < 10 ? "few" : "many" };
    },
    draw: function (v, m, t) {
      var out = [], r = "", s = "", i, x;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i <= 10; i += 2) {
        out.push('<line class="grid" x1="' + t.f2(X(i)) + '" y1="' + Y1 + '" x2="' + t.f2(X(i)) + '" y2="' + Y0 + '"/>');
        out.push(text("num", X(i), Y0 + 14, t.num(i, 0)));
      }
      for (i = 0; i <= 4; i++) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(Y(i / 4)) + '" x2="' + X1 + '" y2="' + t.f2(Y(i / 4)) + '"/>');
        out.push(text("num", X0 - 5, Y(i / 4) + 4, t.num(i / 4, 2), "end"));
      }
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      out.push(text("lab", X1 - 24, Y0 + 28, '<tspan class="it">t</tspan> (min)'));
      for (i = 0; i <= 100; i++) { x = T * i / 100; r += (i ? " L" : "M") + t.f2(X(x)) + " " + t.f2(Y(Math.exp(-K * x))); }
      out.push('<path fill="none" class="line" d="' + r + '"/>');
      for (i = 0; i < m.path.length; i++) s += (i ? " L" : "M") + t.f2(X(i * m.length)) + " " + t.f2(Y(m.path[i]));
      out.push('<path fill="none" stroke-width="1.8" ' + ink("stroke", PLUS) + ' d="' + s + '"/>');
      for (i = 0; i < m.path.length; i++) out.push('<circle r="3" ' + ink("fill", PLUS) + ' cx="' + t.f2(X(i * m.length)) + '" cy="' + t.f2(Y(m.path[i])) + '"/>');
      return out.join("");
    }
  };
})());
